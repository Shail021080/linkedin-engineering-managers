#!/usr/bin/env python3
"""
LinkedIn Engineering Manager Connections Finder
"""

import os
import json
import csv
from dotenv import load_dotenv
from linkedin_scraper import LinkedInScraper
from connection_filter import ConnectionFilter

def main():
    load_dotenv()
    
    # Check credentials
    email = os.getenv('LINKEDIN_EMAIL')
    password = os.getenv('LINKEDIN_PASSWORD')
    
    if not email or not password or email == 'your_email@example.com':
        print("❌ Please set your LinkedIn credentials in the .env file")
        print("Edit .env and replace the placeholder values with your actual LinkedIn email and password")
        return
    
    print(f"Using email: {email}")
    
    # Initialize scraper
    scraper = LinkedInScraper(email=email, password=password)
    
    try:
        # Login to LinkedIn
        print("🔐 Logging into LinkedIn...")
        scraper.login()
        
        # Get connections
        print("📋 Fetching connections...")
        connections = scraper.get_connections()
        
        print(f"Found {len(connections)} total connections")
        
        # Filter for engineering managers
        filter_obj = ConnectionFilter()
        engineering_managers = filter_obj.filter_engineering_managers(connections)
        
        # Save results
        save_results(engineering_managers)
        
        print(f"✅ Found {len(engineering_managers)} engineering managers")
        print("📄 Results saved to engineering_managers.json and engineering_managers.csv")
        
    except KeyboardInterrupt:
        print("\n⚠️  Process interrupted by user")
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        print("🔒 Closing browser...")
        scraper.close()

def save_results(managers):
    """Save results to both JSON and CSV"""
    # Save as JSON
    with open('engineering_managers.json', 'w') as f:
        json.dump(managers, f, indent=2)
    
    # Save as CSV
    if managers:
        with open('engineering_managers.csv', 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=managers[0].keys())
            writer.writeheader()
            writer.writerows(managers)

if __name__ == "__main__":
    main()