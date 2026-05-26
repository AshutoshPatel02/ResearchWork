"""
CMT Conference Scraper
Logs into Microsoft CMT and scrapes conference list
Requires: pip install requests beautifulsoup4
"""

import requests
from bs4 import BeautifulSoup
import json
import os
import re

SESSION_FILE = "cmt_session.json"
CONFERENCE_FILE = "conferences.json"

BASE_URL = "https://cmt3.research.microsoft.com"

def save_conferences(conferences):
    """Save conferences to JSON file"""
    with open(CONFERENCE_FILE, 'w', encoding='utf-8') as f:
        json.dump(conferences, f, indent=2, ensure_ascii=False)
    print(f"Saved {len(conferences)} conferences to {CONFERENCE_FILE}")

def scrape_conferences(email, password):
    """Scrape all conferences from CMT"""
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    })
    
    print("Logging into CMT...")
    
    # Get login page
    login_url = f"{BASE_URL}/User/Login"
    resp = session.get(login_url)
    
    # Extract verification token
    soup = BeautifulSoup(resp.text, 'html.parser')
    token = soup.find('input', {'name': '__RequestVerificationToken'})
    token_value = token['value'] if token else ''
    
    # Login
    login_data = {
        'Email': email,
        'Password': password,
        '__RequestVerificationToken': token_value
    }
    
    resp = session.post(login_url, data=login_data, allow_redirects=True)
    
    if 'Login failed' in resp.text or 'Verify' in resp.url:
        print("Login failed! Check your credentials.")
        return None
    
    print("Logged in successfully!")
    
    # Get all conferences
    print("Fetching conference list...")
    
    conferences = []
    page = 1
    while True:
        # Try different URL patterns CMT might use
        conf_url = f"{BASE_URL}/Conference/List?page={page}" if page > 1 else f"{BASE_URL}/Conference/List"
        resp = session.get(conf_url)
        
        if resp.status_code != 200:
            break
            
        soup = BeautifulSoup(resp.text, 'html.parser')
        
        # Find conference table
        table = soup.find('table', {'class': re.compile('conference|table')})
        if not table:
            # Try alternative - look for conference rows
            rows = soup.find_all('tr')
        else:
            rows = table.find_all('tr')
        
        if not rows:
            break
            
        for row in rows[1:]:  # Skip header
            cols = row.find_all(['td', 'th'])
            if len(cols) < 2:
                continue
                
            try:
                conf = extract_conference_data(cols)
                if conf:
                    conferences.append(conf)
            except:
                continue
        
        page += 1
        if page > 50:  # Safety limit
            break
    
    if not conferences:
        # Alternative: try to get JSON directly
        print("Trying alternative extraction...")
        conferences = scrape_json_conferences(session)
    
    return conferences

def extract_conference_data(cols):
    """Extract conference data from table columns"""
    if len(cols) < 4:
        return None
        
    # Try to find links and text
    name_link = cols[0].find('a')
    if not name_link:
        return None
        
    name = name_link.get_text(strip=True)
    href = name_link.get('href', '')
    
    # Extract other fields - adjust based on actual HTML structure
    conf = {
        'conferenceName': name,
        'shortName': cols[1].get_text(strip=True) if len(cols) > 1 else '',
        'conferenceDate': cols[2].get_text(strip=True) if len(cols) > 2 else '',
        'location': cols[3].get_text(strip=True) if len(cols) > 3 else '',
    }
    
    # Add URL if available
    if href:
        conf['url'] = BASE_URL + href
    
    return conf

def scrape_json_conferences(session):
    """Try to get conferences via API if available"""
    conferences = []
    
    # Try common API endpoints
    for endpoint in ['/api/conferences', '/Conference/AllConferences']:
        try:
            resp = session.get(BASE_URL + endpoint)
            if resp.status_code == 200:
                data = resp.json()
                if isinstance(data, list):
                    for item in data:
                        conf = {
                            'conferenceName': item.get('Name', item.get('ConferenceName', '')),
                            'shortName': item.get('ShortName', ''),
                            'conferenceDate': item.get('ConferenceDate', ''),
                            'location': item.get('Location', ''),
                            'submissionDueDate': item.get('SubmissionDueDate', item.get('DueDate', '')),
                            'researchArea': item.get('ResearchArea', ''),
                        }
                        conferences.append(conf)
        except:
            continue
    
    return conferences

def manual_export():
    """Manual export option - paste your conference data"""
    print("\n" + "="*50)
    print("MANUAL DATA EXPORT")
    print("="*50)
    print("If you can't use the scraper, you can manually add conferences")
    print(f"Edit {CONFERENCE_FILE} directly with your conference data")
    print("\nExample format:")
    print(json.dumps([
        {
            "conferenceName": "CVPR 2026",
            "shortName": "CVPR",
            "conferenceDate": "06/01/2026",
            "location": "Seattle, USA",
            "submissionDueDate": "11/15/2025",
            "researchArea": "Computer Vision",
            "url": "https://cmt3.research.microsoft.com/..."
        }
    ], indent=2))
    print()

if __name__ == "__main__":
    print("CMT Conference Scraper")
    print("="*50)
    
    if not os.path.exists(CONFERENCE_FILE):
        manual_export()
    
    choice = input("1. Scrape from CMT\t2. Manual entry\t3. Use existing data\nChoice: ")
    
    if choice == '1':
        email = input("Email: ").strip()
        password = input("Password: ")
        
        conferences = scrape_conferences(email, password)
        
        if conferences:
            save_conferences(conferences)
            print(f"\nSuccess! Found {len(conferences)} conferences")
        else:
            print("No conferences found or login failed")
            manual_export()
    
    elif choice == '2':
        manual_export()
    
    else:
        print(f"Loading existing data from {CONFERENCE_FILE}")
        if os.path.exists(CONFERENCE_FILE):
            with open(CONFERENCE_FILE, 'r') as f:
                data = json.load(f)
            print(f"Loaded {len(data)} conferences")