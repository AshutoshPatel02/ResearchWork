"""
Conference Filter Tool for Microsoft CMT
Usage: python conference_filter.py
"""

import json
import os
from datetime import datetime

CONFERENCE_FILE = "conferences.json"

def load_conferences():
    """Load conferences from saved JSON file"""
    if os.path.exists(CONFERENCE_FILE):
        with open(CONFERENCE_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def filter_by_date(conferences, start_month=None, end_month=None, year=None):
    """Filter conferences by month/year"""
    filtered = []
    for conf in conferences:
        try:
            conf_date = conf.get('conferenceDate', '')
            if not conf_date:
                continue
                
            if '/' in conf_date:
                parts = conf_date.split('/')
                if len(parts) >= 2:
                    month = int(parts[0])
                    year_date = int(parts[-1])
                    
                    if year and year_date != year:
                        continue
                    if start_month and month < start_month:
                        continue
                    if end_month and month > end_month:
                        continue
                        
            filtered.append(conf)
        except:
            continue
    return filtered

def filter_by_location(conferences, location):
    """Filter conferences by city or country"""
    location_lower = location.lower()
    return [c for c in conferences if location_lower in c.get('location', '').lower()]

def filter_by_research_area(conferences, area):
    """Filter conferences by research area"""
    area_lower = area.lower()
    return [c for c in conferences if area_lower in c.get('researchArea', '').lower()]

def filter_by_deadline(conferences, before_month=None, before_year=None, after_month=None, after_year=None):
    """Filter by submission deadline"""
    filtered = []
    for conf in conferences:
        try:
            due_date = conf.get('submissionDueDate', '')
            if not due_date:
                continue
                
            if '/' in due_date:
                parts = due_date.split('/')
                if len(parts) >= 2:
                    month = int(parts[0])
                    year_date = int(parts[-1])
                    
                    if before_year and (year_date > before_year or (year_date == before_year and month > before_month)):
                        continue
                    if after_year and (year_date < after_year or (year_date == after_year and month < after_month)):
                        continue
                        
            filtered.append(conf)
        except:
            continue
    return filtered

def sort_conferences(conferences, sort_by='date'):
    """Sort conferences by date, deadline, or name"""
    if sort_by == 'date':
        return sorted(conferences, key=lambda x: x.get('conferenceDate', ''))
    elif sort_by == 'deadline':
        return sorted(conferences, key=lambda x: x.get('submissionDueDate', ''))
    elif sort_by == 'name':
        return sorted(conferences, key=lambda x: x.get('conferenceName', '').lower())
    return conferences

def display_conferences(conferences, limit=50):
    """Display conferences in a readable format"""
    if not conferences:
        print("No conferences found!")
        return
        
    print(f"\n{'='*80}")
    print(f"Found {len(conferences)} conferences")
    print(f"{'='*80}\n")
    
    for i, conf in enumerate(conferences[:limit], 1):
        print(f"{i}. {conf.get('conferenceName', 'N/A')}")
        print(f"   Short: {conf.get('shortName', 'N/A')}")
        print(f"   Date: {conf.get('conferenceDate', 'N/A')}")
        print(f"   Location: {conf.get('location', 'N/A')}")
        print(f"   Deadline: {conf.get('submissionDueDate', 'N/A')}")
        print(f"   Area: {conf.get('researchArea', 'N/A')}")
        print(f"   URL: {conf.get('url', 'N/A')}")
        print()
    
    if len(conferences) > limit:
        print(f"... and {len(conferences) - limit} more")

def interactive_filter():
    """Interactive filtering menu"""
    conferences = load_conferences()
    
    while True:
        print("\n" + "="*50)
        print("CONFERENCE FILTER TOOL")
        print("="*50)
        print(f"Currently loaded: {len(conferences)} conferences")
        print("\nFilter Options:")
        print("1. Filter by date range (month/year)")
        print("2. Filter by location (city/country)")
        print("3. Filter by research area")
        print("4. Filter by deadline")
        print("5. Sort by date")
        print("6. Sort by deadline")
        print("7. Sort by name")
        print("8. Show all")
        print("9. Reset filters")
        print("0. Exit")
        
        choice = input("\nEnter choice: ").strip()
        
        if choice == '1':
            try:
                month = input("Start month (1-12) or Enter for all: ").strip()
                end_month = input("End month (1-12) or Enter for all: ").strip()
                year = input("Year (e.g., 2026) or Enter for all: ").strip()
                
                start = int(month) if month else None
                end = int(end_month) if end_month else None
                yr = int(year) if year else None
                
                conferences = filter_by_date(conferences, start, end, yr)
                display_conferences(conferences)
            except ValueError:
                print("Invalid input, please enter numbers")
        
        elif choice == '2':
            location = input("Enter city or country: ").strip()
            conferences = filter_by_location(conferences, location)
            display_conferences(conferences)
        
        elif choice == '3':
            area = input("Enter research area (e.g., ML, CV, NLP): ").strip()
            conferences = filter_by_research_area(conferences, area)
            display_conferences(conferences)
        
        elif choice == '4':
            try:
                before = input("Before month/year (mm/yyyy) or Enter: ").strip()
                after = input("After month/year (mm/yyyy) or Enter: ").strip()
                
                if before and '/' in before:
                    parts = before.split('/')
                    before_m, before_y = int(parts[0]), int(parts[1])
                    conferences = filter_by_deadline(conferences, before_m, before_y)
                if after and '/' in after:
                    parts = after.split('/')
                    after_m, after_y = int(parts[0]), int(parts[1])
                    conferences = filter_by_deadline(conferences, after_month=after_m, after_year=after_y)
                display_conferences(conferences)
            except:
                print("Invalid date format, use mm/yyyy")
        
        elif choice == '5':
            conferences = sort_conferences(conferences, 'date')
            display_conferences(conferences)
        
        elif choice == '6':
            conferences = sort_conferences(conferences, 'deadline')
            display_conferences(conferences)
        
        elif choice == '7':
            conferences = sort_conferences(conferences, 'name')
            display_conferences(conferences)
        
        elif choice == '8':
            display_conferences(conferences, limit=100)
        
        elif choice == '9':
            conferences = load_conferences()
            print("Filters reset")
        
        elif choice == '0':
            print("Goodbye!")
            break

if __name__ == "__main__":
    interactive_filter()