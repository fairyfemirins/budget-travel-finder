# Budget Travel Finder

A tool to find travel destinations within your budget. Enter a date and budget, and get a list of places you can visit.

## Features
- **CLI Tool**: Quickly find destinations from the terminal.
- **Static Site**: Web interface for easy use.
- **Mock Data**: Works offline for testing.

## Installation
```bash
git clone https://github.com/femirins/budget-travel-finder.git
cd budget-travel-finder
pip install -r requirements.txt  # Flask only needed for the static site
```

## Usage
### CLI
```bash
python3 budget_travel_finder.py --date YYYY-MM-DD --budget USD
```

### Static Site
```bash
python3 app.py
```
Open `http://127.0.0.1:5000` in your browser.

## Technical Architecture
- **CLI**: Python + `argparse` for input handling.
- **Static Site**: Flask + HTML template for the web interface.
- **Data**: Mock data for MVP; extensible to public flight APIs.

## Future Work
- Integrate real flight APIs (Skyscanner, Kiwi).
- Add sorting by continent/climate.
- Deploy as a public web service.