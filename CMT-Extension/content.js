// Content Script - runs on CMT page
// Scrapes conference data and responds to popup requests

console.log('CMT Filter Extension loaded');

function scrapeConferences() {
  const conferences = [];
  
  // Method 1: Find tables with conference data
  const tables = document.querySelectorAll('table');
  
  tables.forEach(table => {
    const rows = table.querySelectorAll('tbody tr, tr');
    
    rows.forEach(row => {
      const cells = row.querySelectorAll('td, th');
      if (cells.length < 3) return;
      
      // Look for conference name links
      const link = row.querySelector('a[href*="Conference"], a[href*="/CMT/"]');
      if (!link) return;
      
      const name = link.textContent.trim();
      if (!name || name.length < 2) return;
      
      // Extract data from cells
      const conf = {
        conferenceName: name,
        shortName: extractShortName(cells),
        conferenceDate: extractDate(cells),
        location: extractLocation(cells),
        submissionDueDate: extractDeadline(cells),
        researchArea: extractArea(cells),
        url: link.href
      };
      
      if (conf.conferenceDate || conf.location) {
        conferences.push(conf);
      }
    });
  });
  
  // Method 2: Look for div/list items with conference info
  if (conferences.length === 0) {
    const items = document.querySelectorAll('[class*="conference"], [class*="Conference"]');
    
    items.forEach(item => {
      const text = item.textContent;
      const link = item.querySelector('a[href]');
      
      if (link && text) {
        const name = link.textContent.trim();
        if (name && name.length > 2 && name.length < 100) {
          conferences.push({
            conferenceName: name,
            shortName: '',
            conferenceDate: extractDateFromText(text),
            location: extractLocationFromText(text),
            submissionDueDate: extractDeadlineFromText(text),
            researchArea: '',
            url: link.href
          });
        }
      }
    });
  }
  
  // Method 3: Parse page content for all conference data
  if (conferences.length === 0) {
    const pageText = document.body.innerText;
    
    // Look for patterns like "CVPR 2026", "ICML", "NeurIPS", etc.
    const confPatterns = [
      /([A-Z]{2,10}\s*\d{4})/g,
      /(CVPR|ICML|NeurIPS|ICCV|ECCV|AAAI|IJCAI|ACL|EMNLP|KDD|ICLR|ICRA|IROS|RSS)\s*(\d{4})/gi
    ];
    
    confPatterns.forEach(pattern => {
      let match;
      while ((match = pattern.exec(pageText)) !== null) {
        conferences.push({
          conferenceName: match[0],
          shortName: match[1] || '',
          conferenceDate: match[2] ? '01/01/' + match[2] : '',
          location: '',
          submissionDueDate: '',
          researchArea: '',
          url: ''
        });
      }
    });
  }
  
  // Remove duplicates
  const seen = new Set();
  const unique = conferences.filter(c => {
    const key = c.conferenceName.toLowerCase();
    if (seen.has(key)) return false;
    seen.add(key);
    return true;
  });
  
  return unique;
}

function extractShortName(cells) {
  for (let cell of cells) {
    const text = cell.textContent.trim();
    if (text && text.length > 1 && text.length < 15 && /^[A-Z][a-zA-Z]{1,8}$/.test(text)) {
      return text;
    }
  }
  return '';
}

function extractDate(cells) {
  for (let cell of cells) {
    const text = cell.textContent.trim();
    if (/\d{1,2}[\/\-]\d{1,2}[\/\-]\d{2,4}/.test(text)) {
      return text;
    }
  }
  return '';
}

function extractLocation(cells) {
  for (let cell of cells) {
    const text = cell.textContent.trim();
    if (text.length > 2 && /[A-Za-z]/.test(text) && !/<[a-z]/.test(text)) {
      return text;
    }
  }
  return '';
}

function extractDeadline(cells) {
  for (let cell of cells) {
    const text = cell.textContent.toLowerCase();
    if (text.includes('due') || text.includes('deadline')) {
      const match = text.match(/(\d{1,2}[\/\-]\d{1,2}[\/\-]\d{2,4})/);
      if (match) return match[1];
    }
  }
  return '';
}

function extractArea(cells) {
  for (let cell of cells) {
    const text = cell.textContent.toLowerCase();
    const areas = ['machine learning', 'vision', 'nlp', 'nlp', 'robotics', 'ai', 'data mining', 'hardware'];
    for (const area of areas) {
      if (text.includes(area)) {
        return area;
      }
    }
  }
  return '';
}

function extractDateFromText(text) {
  const match = text.match(/(\d{1,2})[\/\-](\d{1,2})[\/\-](\d{2,4})/);
  if (match) return match[0];
  const yearMatch = text.match(/(20\d{2})/);
  if (yearMatch) return '01/01/' + yearMatch[1];
  return '';
}

function extractLocationFromText(text) {
  const locations = ['USA', 'UK', 'Canada', 'Japan', 'China', 'Germany', 'France', 'Italy', 'Spain', 'Australia', 'Korea', 'Singapore', 'Seoul', 'Tokyo', 'London', 'Paris', 'Berlin'];
  for (const loc of locations) {
    if (text.includes(loc)) return loc;
  }
  return '';
}

function extractDeadlineFromText(text) {
  const match = text.match(/(?:due|deadline)[:\s]*(\d{1,2})[\/\-](\d{1,2})[\/\-](\d{2,4})/i);
  if (match) return match[1] + '/' + match[2] + '/' + match[3];
  return '';
}

// Listen for messages from popup
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  if (request.action === 'scrape') {
    const conferences = scrapeConferences();
    sendResponse({ conferences });
  }
  return true;
});

// Also export for debugging
window.cmtScrape = scrapeConferences;