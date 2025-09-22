import json
import time
import os
from datetime import datetime

# Ensure data directory exists
os.makedirs('data', exist_ok=True)

def load_mock_data():
    try:
        with open('data/mock_news.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        # Fallback mock data
        return [
            {"title": "AI Trends 2025", "content": "AI assistants are becoming more integrated with live data.", "date": "2025-09-20"},
            {"title": "Research Tools Evolve", "content": "New tools combine PDFs and web data for better insights.", "date": "2025-09-21"}
        ]

def simulate_live_ingestion():
    """Simulate incremental ingestion: Add a new item every 10 seconds."""
    data = load_mock_data()
    counter = len(data) + 1
    
    print("Starting mock live ingestion... (Press Ctrl+C to stop)")
    print("Initial data loaded:", len(data), "items")
    
    while True:
        # Add a new mock item
        new_item = {
            "title": f"Breaking News {counter}: New Research Insight",
            "content": f"Updated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}: Incremental data processing improves efficiency by {counter*5}%.",
            "date": datetime.now().strftime('%Y-%m-%d')
        }
        data.append(new_item)
        counter += 1
        
        # Write to processed file
        with open('data/processed_news.json', 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"Added item {counter-1}. Total: {len(data)}. File updated: data/processed_news.json")
        time.sleep(10)  # Simulate delay (adjust to 60 for slower updates)

if __name__ == "__main__":
    simulate_live_ingestion()