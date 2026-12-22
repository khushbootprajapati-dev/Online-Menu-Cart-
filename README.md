# DORA · Smart Restaurant

**Scan. Order. Enjoy.**

DORA is a restaurant ordering and management student project. This repository contains a static GitHub Pages front-end and a PHP + MySQL backend option (and existing Flask development backend).

## Customer features
- Premium dark charcoal theme with orange-red highlights.
- Responsive homepage, menu, cart and checkout pages.
- 30 food and drink choices with category filters and search.
- Separate Chicken Biryani and Paneer Biryani dishes.
- Add to cart, change quantity, remove items and calculate totals.
- QR table selection, customer order tracking and feedback.
- Optional PHP + MySQL backend in `/backend` for persistent food, table, order and order-detail records.
- Password-protected PHP admin dashboard at `/backend/admin.php`.
- Printable QR codes for all 10 restaurant tables (`tables.html`), with automatic table detection.

## Restaurant management
- Kitchen dashboard with Received, Preparing, Ready and Served order statuses.
- Staff console and floor overview for 10 tables.
- SQLite database created automatically for local use.
- Optional hosted database through DATABASE_URL.

## View the static website
After GitHub Pages is enabled for the main branch and root folder, open:
https://khushbootprajapati-dev.github.io/Online-Menu-Cart-/

GitHub Pages can display the static front-end only. It cannot run Flask, save orders to the restaurant database or operate the kitchen/floor dashboards.

## Run Flask locally in VS Code (Windows)
1. Open the downloaded repository folder in VS Code.
2. Open Terminal → New Terminal.
3. Create the virtual environment: `py -m venv .venv`
4. Install packages: `..venv\Scripts\python.exe -m pip install -r requirements.txt`
5. Set a kitchen PIN: `$env:KITCHEN_PIN="choose-your-own-pin"`
6. Start the server: `..venv\Scripts\python.exe app.py`
7. Open `http://127.0.0.1:5000`.

Run all commands from the repository folder. PowerShell activation is not required.

## Flask routes
- `/` — DORA ordering website
- `/api/menu` — menu data
- `/api/orders` — create an order
- `/qr` — Flask-generated printable QR codes for tables 1–10
- `tables.html` — static QR generator for GitHub Pages
- `track.html` — customer order status page
- `/floor` — table availability overview
- `/kitchen` — kitchen order dashboard
- `/staff` — staff console (requires kitchen PIN)

## PHP + MySQL hosting option
See `backend/README.md` for the database import, PHP upload and GitHub Pages API connection steps. GitHub Pages cannot execute PHP; the PHP API must be hosted separately on a PHP + MySQL provider. Update `config.js` with that backend HTTPS URL.

## Existing Flask development backend

GitHub Pages hosts only the static HTML/CSS/JavaScript front end. It cannot run Flask. To enable live order submission, shared order tracking, kitchen updates and staff dashboards:
1. Deploy `app.py` to a Python-capable host.
2. Configure `SECRET_KEY`, `KITCHEN_PIN`, `DATABASE_URL`, and `PUBLIC_BASE_URL` on that host.
3. Open `config.js` and set `window.DORA_API_BASE` to the deployed Flask app base URL (without a trailing slash).
4. Keep a persistent hosted database configured through `DATABASE_URL`.
5. Re-deploy the GitHub Pages site after saving `config.js`.

Until the Flask backend is deployed and connected, the static menu/cart can be browsed, but live orders, shared tracking and admin data will not work.

## Demo payment notice
Checkout/payment is a student demonstration only. No money is collected, and no real card or UPI credentials should be entered.
