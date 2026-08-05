# IP Intelligence Dashboard

A Flask-based cybersecurity investigation tool that analyzes IP addresses by combining **geolocation data** and **threat intelligence** into a single, easy-to-use web dashboard.

The tool validates an IP address, looks up its physical location and network ownership, checks its reputation against the [AbuseIPDB](https://www.abuseipdb.com/) threat database, stores the results in a local SQLite database, and lets you export a professional PDF report of each investigation.

---

## Features

- **IP Validation** — Accepts both IPv4 and IPv6 addresses, with automatic detection of the address version.
- **Geolocation Lookup** — Country, region, city, postal code, timezone, ASN, organization, and exact coordinates, fetched from `ipapi.co` with an automatic fallback to `ipinfo.io`.
- **Threat Intelligence** — Abuse confidence score, total abuse reports, last-reported date, usage type, and domain, powered by the AbuseIPDB API.
- **Threat Classification** — Each IP is automatically rated:
  - `LOW` — abuse confidence score ≤ 30
  - `MEDIUM` — abuse confidence score ≤ 60
  - `HIGH` — abuse confidence score > 60
- **Interactive Map** — Visualize the IP's location on a Leaflet/OpenStreetMap map.
- **PDF Report Generation** — Download a formatted `investigation_report.pdf` for any investigated IP.
- **Bulk Analysis** — Upload a plain-text file (one IP per line) and analyze hundreds of addresses in one go.
- **Investigation History** — Every search is saved to a SQLite database with a timestamp; records can be reviewed or deleted.
- **Analytics Dashboard** — Summary statistics of all investigations, broken down by threat level.

---

## Project Structure

```
ip-intelligence-dashboard/
├── app.py                      # Flask application, routes, and request handling
├── config.py                   # App configuration loaded from .env
├── requirements.txt            # Python dependencies
├── database.db                 # SQLite database (created automatically)
├── models/
│   └── database.py             # SQLite connection and queries
├── services/
│   ├── validation_service.py   # IPv4/IPv6 validation
│   ├── ip_service.py           # Geolocation (ipapi.co -> ipinfo.io -> fallback)
│   ├── threat_service.py       # AbuseIPDB threat intelligence
│   └── report_service.py       # PDF report generation (reportlab)
├── templates/                  # Jinja2 HTML templates
│   ├── index.html              # Main investigation page
│   ├── history.html            # Investigation history
│   ├── bulk.html               # Bulk IP analysis
│   └── analytics.html          # Analytics / statistics
├── static/                     # Static assets
├── utils/                      # Helper utilities (currently unused)
├── test_api.py                 # API test script
├── test_ipwho.py               # Test script for the IP lookup fallback
├── venv/                       # Virtual environment (created during setup)
└── .env                        # Environment variables (not committed to git)
```

---

## Prerequisites

- **Python 3.8+** installed on your machine
- An internet connection (for the geolocation and threat APIs)
- An **AbuseIPDB API key** (free tier available) — [sign up here](https://www.abuseipdb.com/register)

---

## Setup & Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd ip-intelligence-dashboard
```

### 2. Create a virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root (or edit the existing one) with the following contents:

```
SECRET_KEY=your-secret-key-here
ABUSEIPDB_API_KEY=your-abuseipdb-api-key-here
```

| Variable            | Description                                                  |
| ------------------- | ------------------------------------------------------------ |
| `SECRET_KEY`        | Flask secret key used for session security. Use any random string. |
| `ABUSEIPDB_API_KEY` | Your personal AbuseIPDB API key. Required for threat intelligence lookups. |

> **Note:** `.env` is listed in `.gitignore`, so your API key will never be committed to version control.

### 5. Run the application

```bash
python app.py
```

The app starts in debug mode. Open your browser and visit:

```
http://127.0.0.1:5000
```

The SQLite database (`database.db`) and its `investigations` table are created automatically on first run.

---

## Usage

### Investigate a single IP

1. On the **Dashboard** page, enter an IPv4 or IPv6 address (e.g., `8.8.8.8`) in the search box.
2. Click **Investigate IP**.
3. Review the results:
   - **Geolocation** — location, network, and organization details
   - **Threat Intelligence** — abuse score, reports, and threat-level badge
   - **IP Location Map** — the IP's position plotted on a map
4. Click **Download PDF Report** to save an investigation report.

### Bulk analysis

1. Open the **Bulk Analysis** page.
2. Upload a plain-text file containing one IP address per line (blank lines are ignored).
3. Submit the file. Each valid IP is analyzed and the results are displayed in a table and saved to history.

### History

- Open **History** to view every saved investigation with its timestamp.
- Use the **Delete** option to remove individual records.

### Analytics

- Open **Analytics** to see the total number of investigations broken down by threat level (Low / Medium / High).

---

## API Endpoints

| Route              | Method(s) | Description                                      |
| ------------------ | --------- | ------------------------------------------------ |
| `/`                | GET, POST | Main dashboard — investigate a single IP address |
| `/history`         | GET       | List all saved investigations                    |
| `/delete/<id>`     | GET       | Delete a saved investigation by ID               |
| `/report?ip=<ip>`  | GET       | Download a PDF report for the given IP           |
| `/bulk`            | GET, POST | Upload a file for bulk IP analysis               |
| `/analytics`       | GET       | View threat-level statistics                     |

---

## How It Works

1. **Validation** — The submitted address is validated with Python's `ipaddress` module; only valid IPv4/IPv6 addresses proceed.
2. **Geolocation** — The app first queries `ipapi.co`. If that fails, it falls back to `ipinfo.io`. If both are unreachable, it returns demo data so the interface still functions offline.
3. **Threat Intelligence** — The IP is checked against the AbuseIPDB API over the last 90 days. The returned `abuseConfidenceScore` (0–100) is mapped to a Low/Medium/High threat level.
4. **Storage** — Successful investigations are saved to the SQLite `investigations` table.
5. **Reporting** — Results are rendered in the web UI and can be exported to a PDF via `reportlab`.

---

## Troubleshooting

| Problem                                         | Solution                                                      |
| ----------------------------------------------- | ------------------------------------------------------------- |
| `Threat Intelligence Error`                     | Your AbuseIPDB API key is missing or invalid. Check `.env` and the AbuseIPDB dashboard. |
| `Geolocation Error` / no location data          | Internet connection required. The app retries with a second provider, then falls back to demo data. |
| Port `5000` already in use                      | Change the port in `app.py` or run `flask run --port <port>`. |
| Modules not found                               | Make sure you activated the virtual environment and ran `pip install -r requirements.txt`. |

---

## Disclaimer

This tool is intended for **educational and defensive security use** only. Threat scores are based on third-party data and should not be the sole basis for blocking decisions. The user is responsible for complying with applicable laws and the terms of service of the APIs used.
