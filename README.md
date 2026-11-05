# Clear Source

IT 4998 Capstone Project
Konstantine Kezevadze

## Project Overview

Clear Source is a web-based information dashboard
designed to help NYC small businesses find relevant
public business information more easily.

## First Prototype Feature

The first prototype allows users to filter business
information by topic. Flask retrieves matching records
from a SQLite database and displays them on a
responsive dashboard.

## Technologies

- Python
- Flask
- SQLite
- HTML
- CSS

## Local Setup

1. Create and activate a Python virtual environment.
2. Install dependencies: pip install -r requirements.txt
3. Initialize the database: python init_db.py
4. Start the application: python app.py
5. Visit http://127.0.0.1:5000

## Accessibility

The interface includes semantic HTML, labeled
form controls, visible keyboard focus, readable
text, and a responsive layout.

## Current Limitations

This is an academic prototype using demonstration
records. It does not yet retrieve live information,
send alerts, or support user accounts.
