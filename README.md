# Online Menu Cart — Flask restaurant ordering system

The original static GitHub Pages demo is retained. The Flask version starts with app.py.

## Included workflow
- QR codes for tables 1–7; scanning selects the matching table.
- Digital menu, category filters, cart and checkout.
- Orders saved to SQLite locally; configure DATABASE_URL for MySQL.
- Cash at counter or online-payment demo placeholder (no real money is collected).
- PIN-protected kitchen dashboard with Received, Preparing, Ready and Served statuses.
- Customer order tracking and rating/feedback.

## Run locally in VS Code on Windows
1. Install Python 3.10+ and open this repository in VS Code.
2. Terminal → New Terminal.
3. Run: py -m venv .venv
4. Activate: .venv\\Scripts\\activate
5. Install: pip install -r requirements.txt
6. Set a kitchen PIN in PowerShell: $env:KITCHEN_PIN="choose-your-own-pin"
7. Set a secret: $env:SECRET_KEY="a-long-random-secret"
8. Run: py app.py
9. Open http://127.0.0.1:5000
10. Open /qr for table QR codes and /kitchen for the kitchen dashboard.

The database is created automatically.

## Hosting
GitHub Pages cannot run Flask or MySQL. Deploy app.py to a Python-capable host. Build command: pip install -r requirements.txt. Start command: gunicorn app:app. Configure SECRET_KEY, KITCHEN_PIN, DATABASE_URL and PUBLIC_BASE_URL. Use a persistent hosted database for production; hosted local SQLite storage may not persist.

## Payment note
Online payment is a demo placeholder only. No card or UPI details are requested and no money is collected. Do not enter real payment credentials.
