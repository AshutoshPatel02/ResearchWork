let allConferences = [];

document.getElementById('scrapeBtn').addEventListener('click', scrapeConferences);
document.getElementById('resetBtn').addEventListener('click', resetFilters);
document.getElementById('exportJson').addEventListener('click', exportJson);
document.getElementById('exportCsv').addEventListener('click', exportCsv);

document.getElementById('location').addEventListener('input', applyFilters);
document.getElementById('area').addEventListener('input', applyFilters);
document.getElementById('year').addEventListener('change', applyFilters);
document.getElementById('deadline').addEventListener('change', applyFilters);
document.getElementById('sort').addEventListener('change', applyFilters);

async function scrapeConferences() {
  updateStatus('Scraping conferences...', 'info', true);
  
  try {
    const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
    
    const results = await chrome.tabs.sendMessage(tab.id, { action: 'scrape' });
    
    if (results && results.conferences) {
      allConferences = results.conferences;
      updateStatus(`Found ${allConferences.length} conferences!`, 'success');
      applyFilters();
    } else {
      updateStatus('No conferences found. Try refreshing CMT page.', 'error');
    }
  } catch (e) {
    updateStatus('Error: Make sure CMT page is loaded', 'error');
  }
}

function parseDate(str) {
  if (!str) return null;
  const match = str.match(/(\d{1,2})[\/\-](\d{1,2})[\/\-](\d{2,4})/);
  if (match) {
    let year = parseInt(match[3]);
    if (year < 100) year += 2000;
    return new Date(year, parseInt(match[1]) - 1, parseInt(match[2]));
  }
  return null;
}

function applyFilters() {
  const locFilter = document.getElementById('location').value.toLowerCase();
  const areaFilter = document.getElementById('area').value.toLowerCase();
  const yearFilter = document.getElementById('year').value;
  const deadlineFilter = document.getElementById('deadline').value;
  const sortFilter = document.getElementById('sort').value;
  
  let filtered = allConferences.filter(conf => {
    const loc = (conf.location || '').toLowerCase();
    const area = (conf.researchArea || conf.area || '').toLowerCase();
    const date = conf.conferenceDate || '';
    const due = conf.submissionDueDate || conf.deadline || '';
    
    if (locFilter && !loc.includes(locFilter)) return false;
    if (areaFilter && !area.includes(areaFilter)) return false;
    if (yearFilter && !date.includes(yearFilter) && !date.includes(yearFilter)) return false;
    
    if (deadlineFilter) {
      const dl = parseDate(due);
      if (dl && dl > new Date(deadlineFilter)) return false;
    }
    
    return true;
  });
  
  filtered.sort((a, b) => {
    if (sortFilter === 'name') return (a.conferenceName || a.name || '').localeCompare(b.conferenceName || b.name || '');
    if (sortFilter === 'date') {
      const da = parseDate(a.conferenceDate || a.date);
      const db = parseDate(b.conferenceDate || b.date);
      return (da || new Date(0)) - (db || new Date(0));
    }
    if (sortFilter === 'deadline') {
      const da = parseDate(a.submissionDueDate || a.deadline);
      const db = parseDate(b.submissionDueDate || b.deadline);
      return (da || new Date(0)) - (db || new Date(0));
    }
    if (sortFilter === 'location') return (a.location || '').localeCompare(b.location || '');
    return 0;
  });
  
  renderTable(filtered);
  document.getElementById('results').textContent = `${filtered.length} conferences found (${allConferences.length} total)`;
}

function renderTable(data) {
  const tbody = document.getElementById('tableBody');
  tbody.innerHTML = data.slice(0, 100).map(c => `
    <tr>
      <td><strong>${c.conferenceName || c.name || '-'}</strong></td>
      <td>${c.conferenceDate || c.date || '-'}</td>
      <td>${c.location || '-'}</td>
      <td>${c.submissionDueDate || c.deadline || '-'}</td>
    </tr>
  `).join('');
}

function resetFilters() {
  document.getElementById('location').value = '';
  document.getElementById('area').value = '';
  document.getElementById('year').value = '';
  document.getElementById('deadline').value = '';
  document.getElementById('sort').value = 'name';
  applyFilters();
}

function exportJson() {
  const data = JSON.stringify(allConferences, null, 2);
  downloadFile(data, 'conferences.json', 'application/json');
}

function exportCsv() {
  const headers = ['Conference', 'Short Name', 'Date', 'Location', 'Deadline', 'Area'];
  const rows = allConferences.map(c => [
    c.conferenceName || c.name || '',
    c.shortName || '',
    c.conferenceDate || c.date || '',
    c.location || '',
    c.submissionDueDate || c.deadline || '',
    c.researchArea || c.area || ''
  ].map(v => '"' + v.replace(/"/g, '""') + '"').join(','));
  
  const csv = [headers.join(','), ...rows].join('\n');
  downloadFile(csv, 'conferences.csv', 'text/csv');
}

function downloadFile(content, filename, type) {
  const blob = new Blob([content], { type });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  a.click();
}

function updateStatus(msg, type, loading = false) {
  const el = document.getElementById('status');
  el.textContent = (loading ? '<span class="spinner"></span> ' : '') + msg;
  el.className = 'status ' + type;
}