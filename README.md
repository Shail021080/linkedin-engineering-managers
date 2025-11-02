# LinkedIn Engineering Manager Connections

A tool to access LinkedIn 1st level connections and filter for engineering managers.

## Setup

1. **Create virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Download ChromeDriver:**
   ```bash
   curl -o chromedriver.zip "https://storage.googleapis.com/chrome-for-testing-public/141.0.7390.122/mac-arm64/chromedriver-mac-arm64.zip"
   unzip chromedriver.zip
   chmod +x chromedriver-mac-arm64/chromedriver
   ```

4. **Configure LinkedIn credentials:**
   ```bash
   cp .env.example .env
   # Edit .env with your LinkedIn email and password
   ```

5. **Run the tool:**
   ```bash
   python main.py
   ```

## Features

- Fetch 1st level LinkedIn connections using web scraping
- Filter connections by job title (Engineering Manager, Director of Engineering, etc.)
- Export results to both CSV and JSON formats
- Smart filtering with scoring system for better accuracy

## Important Notes

- Use responsibly and respect LinkedIn's terms of service
- Don't run too frequently to avoid detection
- Keep your credentials secure in the .env file
- The tool includes delays and stealth features to be respectful

## Output

Results are saved to:
- `engineering_managers.json` - JSON format with full details
- `engineering_managers.csv` - CSV format for spreadsheet analysis