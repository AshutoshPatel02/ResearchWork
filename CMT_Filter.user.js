// ==UserScript==
// @name         CMT Conference Filter+
// @namespace    http://tampermonkey.net/
// @version      1.0
// @description  Filter and sort CMT conferences by date, location, research area
// @author      You
// @match        https://cmt3.research.microsoft.com/Conference/List*
// @grant        none
// ==/UserScript==

(function() {
    'use strict';

    const style = `
        .cmt-filter-panel {
            position: fixed;
            top: 60px;
            right: 10px;
            width: 280px;
            background: #f8f9fa;
            border: 1px solid #ddd;
            border-radius: 8px;
            padding: 15px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
            z-index: 9999;
            font-family: 'Segoe UI', sans-serif;
            font-size: 13px;
        }
        .cmt-filter-panel h3 {
            margin: 0 0 12px 0;
            color: #0078d4;
            font-size: 15px;
            border-bottom: 2px solid #0078d4;
            padding-bottom: 8px;
        }
        .cmt-filter-row {
            margin-bottom: 10px;
        }
        .cmt-filter-row label {
            display: block;
            font-weight: 600;
            margin-bottom: 4px;
            color: #333;
        }
        .cmt-filter-row input, .cmt-filter-row select {
            width: 100%;
            padding: 6px 8px;
            border: 1px solid #ccc;
            border-radius: 4px;
            box-sizing: border-box;
        }
        .cmt-btn {
            background: #0078d4;
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 4px;
            cursor: pointer;
            width: 100%;
            margin-top: 8px;
            font-weight: 600;
        }
        .cmt-btn:hover { background: #005a9e; }
        .cmt-btn.secondary {
            background: #6c757d;
            margin-top: 4px;
        }
        .cmt-results-count {
            text-align: center;
            color: #666;
            margin-top: 10px;
            padding: 8px;
            background: #e9ecef;
            border-radius: 4px;
        }
        .cmt-conference-row.hidden { display: none !important; }
    `;

    function addStyles() {
        const styleEl = document.createElement('style');
        styleEl.textContent = style;
        document.head.appendChild(styleEl);
    }

    function createFilterPanel() {
        const panel = document.createElement('div');
        panel.className = 'cmt-filter-panel';
        panel.innerHTML = `
            <h3>🎯 Filter Conferences</h3>
            <div class="cmt-filter-row">
                <label>Location (City/Country)</label>
                <input type="text" id="cmt-loc-filter" placeholder="e.g., Seattle, USA">
            </div>
            <div class="cmt-filter-row">
                <label>Research Area</label>
                <input type="text" id="cmt-area-filter" placeholder="e.g., ML, CV, NLP">
            </div>
            <div class="cmt-filter-row">
                <label>Conference Year</label>
                <select id="cmt-year-filter">
                    <option value="">All Years</option>
                    <option value="2026">2026</option>
                    <option value="2027">2027</option>
                </select>
            </div>
            <div class="cmt-filter-row">
                <label>Deadline Before</label>
                <input type="date" id="cmt-deadline-filter">
            </div>
            <div class="cmt-filter-row">
                <label>Sort By</label>
                <select id="cmt-sort-filter">
                    <option value="name">Name (A-Z)</option>
                    <option value="date">Conference Date</option>
                    <option value="deadline">Submission Deadline</option>
                </select>
            </div>
            <button class="cmt-btn" id="cmt-apply-filter">Apply Filters</button>
            <button class="cmt-btn secondary" id="cmt-reset-filter">Reset</button>
            <div class="cmt-results-count" id="cmt-count">0 conferences</div>
        `;
        document.body.appendChild(panel);

        document.getElementById('cmt-apply-filter').addEventListener('click', applyFilters);
        document.getElementById('cmt-reset-filter').addEventListener('click', resetFilters);
    }

    function getConferenceRows() {
        const rows = [];
        let table = document.querySelector('table');
        if (table) {
            const trs = table.querySelectorAll('tbody tr, tr');
            trs.forEach(tr => {
                if (tr.querySelector('a')) rows.push(tr);
            });
        }
        // Fallback: look for any rows with conference links
        if (rows.length === 0) {
            document.querySelectorAll('tr').forEach(tr => {
                if (tr.textContent.match(/confer/i) || tr.querySelector('a[href*="Conference"]')) {
                    rows.push(tr);
                }
            });
        }
        return rows;
    }

    function extractDate(text) {
        const match = text.match(/(\d{1,2})[\/\-](\d{1,2})[\/\-](\d{2,4})/);
        if (match) {
            return new Date(parseInt(match[3]) + (match[3].length === 2 ? 2000 : 0), parseInt(match[1]), parseInt(match[2]));
        }
        return null;
    }

    function applyFilters() {
        const locFilter = document.getElementById('cmt-loc-filter').value.toLowerCase();
        const areaFilter = document.getElementById('cmt-area-filter').value.toLowerCase();
        const yearFilter = document.getElementById('cmt-year-filter').value;
        const deadlineFilter = document.getElementById('cmt-deadline-filter').value;
        const sortFilter = document.getElementById('cmt-sort-filter').value;

        const rows = getConferenceRows();
        let visibleCount = 0;

        rows.forEach(row => {
            const text = row.textContent.toLowerCase();
            let show = true;

            if (locFilter && !text.includes(locFilter)) show = false;
            if (areaFilter && !text.includes(areaFilter)) show = false;
            if (yearFilter && !text.includes(yearFilter)) show = false;

            if (deadlineFilter) {
                const deadlineDate = new Date(deadlineFilter);
                // Check if there's a deadline date in the row
                const deadlineMatch = row.textContent.match(/due.*?(\d{1,2})[\/\-](\d{1,2})[\/\-](\d{2,4})/i);
                if (deadlineMatch) {
                    const d = new Date(parseInt(deadlineMatch[3]) + (deadlineMatch[3].length === 2 ? 2000 : 0), parseInt(deadlineMatch[1]) - 1, parseInt(deadlineMatch[2]));
                    if (d > deadlineDate) show = false;
                }
            }

            if (show) {
                row.classList.remove('hidden');
                visibleCount++;
            } else {
                row.classList.add('hidden');
            }
        });

        // Sort rows
        if (sortFilter) {
            const table = document.querySelector('table tbody');
            if (table) {
                const sortedRows = Array.from(rows).sort((a, b) => {
                    if (sortFilter === 'name') return a.textContent.localeCompare(b.textContent);
                    if (sortFilter === 'date') {
                        const da = extractDate(a.textContent) || new Date(0);
                        const db = extractDate(b.textContent) || new Date(0);
                        return da - db;
                    }
                    if (sortFilter === 'deadline') {
                        const da = extractDate(a.textContent.replace(/.*due/gi, '')) || new Date(0);
                        const db = extractDate(b.textContent.replace(/.*due/gi, '')) || new Date(0);
                        return da - db;
                    }
                    return 0;
                });
                sortedRows.forEach(r => table.appendChild(r));
            }
        }

        document.getElementById('cmt-count').textContent = `${visibleCount} conferences`;
    }

    function resetFilters() {
        document.getElementById('cmt-loc-filter').value = '';
        document.getElementById('cmt-area-filter').value = '';
        document.getElementById('cmt-year-filter').value = '';
        document.getElementById('cmt-deadline-filter').value = '';
        document.getElementById('cmt-sort-filter').value = 'name';

        document.querySelectorAll('.cmt-conference-row').forEach(r => r.classList.remove('hidden'));

        const rows = getConferenceRows();
        document.getElementById('cmt-count').textContent = `${rows.length} conferences`;
    }

    // Initialize
    function init() {
        if (document.querySelector('.cmt-filter-panel')) return; // Already added
        addStyles();
        createFilterPanel();

        setTimeout(() => {
            const rows = getConferenceRows();
            document.getElementById('cmt-count').textContent = `${rows.length} conferences`;
        }, 1500);
    }

    // Wait for page load
    if (document.readyState === 'complete') {
        init();
    } else {
        window.addEventListener('load', init);
    }
})();