# 🏋️ Cut/Bulk Tracker

A personal fitness tracking system built with **Python**, **MySQL**, and **Power BI** — designed to log daily weight, calories, and macros, and visualize progress through an interactive dashboard.

> Built and maintained during an active cut phase. All data shown is real.

---

## 📸 Screenshots

### App — Daily Log
![App](docs/screenshots/app.png)

### Dashboard — Overview
![Overview](docs/screenshots/overview.png)

### Dashboard — Deep Dive
![Deep Dive](docs/screenshots/deepdive.png)

---

## 🎯 Features

- **Custom GUI** built with `customtkinter` — dark theme, clean layout, date picker
- **MySQL database** with full CRUD support (insert, update, upsert)
- **CSV bulk import** — import historical data from a spreadsheet in one command
- **Power BI dashboard** with two pages:
  - **Overview:** weight evolution, daily calories with target line, macros breakdown, daily steps
  - **Deep Dive:** 7-day moving average, training vs rest day calories, % days on target, dynamic protein target based on current weight
- **DAX measures** — current weight, total weight lost, moving averages, conditional formatting, dynamic targets
- **Secure credentials** via `.env` file — never hardcoded

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.x |
| GUI | customtkinter, tkcalendar |
| Database | MySQL 8.x |
| DB connector | mysql-connector-python |
| Config | python-dotenv |
| Visualisation | Power BI Desktop (DAX) |
| Version control | Git / GitHub |

---

## 📁 Project Structure

```
cut-bulk-tracker/
├── .env.example         # Credentials template
├── .gitignore
├── requirements.txt
├── sql/
│   └── schema.sql       # DB setup script
├── src/
│   ├── database.py      # DB access layer (connection, CRUD)
│   ├── ui_app.py        # GUI application
│   └── import_csv.py    # Bulk historical data import
├── powerbi/
│   └── dashboard.pbix   # Power BI report (not included — see screenshots)
└── docs/
    └── screenshots/
        ├── app.png
        ├── overview.png
        └── deepdive.png
```

---

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone https://github.com/LimitlessGrey/cut-bulk-tracker.git
cd cut-bulk-tracker
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up the database

Make sure you have **MySQL 8.x** installed and running. Then run the schema script:

```bash
mysql -u root -p < sql/schema.sql
```

Or open `sql/schema.sql` in MySQL Workbench and execute it.

### 4. Configure credentials

Copy the template and fill in your own credentials:

```bash
cp .env.example .env
```

Edit `.env`:

```
DB_HOST=localhost
DB_USER=your_user
DB_PASSWORD=your_password
DB_NAME=weight_tracker
```

### 5. Run the app

```bash
cd src
python ui_app.py
```

---

## 📊 DAX Measures (Power BI)

| Measure | Description |
|---|---|
| `Current Weight` | Last recorded weight value |
| `Total Weight Lost` | Difference between first and last weigh-in |
| `Avg Daily Calories` | Average daily caloric intake |
| `Training Days` | Count of days where training was logged |
| `Weight 7D MA` | 7-day moving average of body weight |
| `Avg Calories Training Days` | Average calories on training days only |
| `Avg Calories Rest Days` | Average calories on rest days only |
| `% Days On Target` | % of days within the 1900 kcal target |
| `Avg Daily Protein` | Average daily protein intake |
| `Protein Target` | Dynamic target = current weight × 2.0 g/kg |
| `Protein vs Target` | Difference between actual and target protein |

---

## 📈 Key Insights (as of May 2026)

- **3.8 kg lost** since March 21, 2026
- **28 training days** out of 42 tracked (~67%)
- **Average 1,910 kcal/day** — within 1% of the 1,900 kcal target
- **51% of days** within calorie target — yet consistent downward trend
- **Protein averaging 124g/day** — 19g below the dynamic target of 143g

---

## 🔒 Notes

- The `.pbix` file is excluded from the repository as it contains embedded personal data. Screenshots are provided instead.
- The `.env` file is excluded via `.gitignore`. Use `.env.example` as a template.
- Historical data was imported via `import_csv.py` from a manually compiled spreadsheet.

---

## 👤 Author

**Francisco Stigliano**
Data Analyst | Python · SQL · Power BI

[![LinkedIn](https://img.shields.io/badge/LinkedIn-franciscostigliano-blue?logo=linkedin)](https://linkedin.com/in/franciscostigliano)
[![GitHub](https://img.shields.io/badge/GitHub-LimitlessGrey-black?logo=github)](https://github.com/LimitlessGrey)
