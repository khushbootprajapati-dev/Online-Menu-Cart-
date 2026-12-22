# DORA PHP + MySQL backend

This folder is intended for PHP hosting (cPanel/shared hosting or another host with PHP 8.1+ and MySQL 8/MariaDB).

## Files
- `schema.sql`: creates `food_items`, `restaurant_tables`, `orders`, `order_details`, and seeds the existing DORA menu plus 10 tables.
- `config.php`: PDO database connection and restricted CORS.
- `orders.php`: POST creates an order; GET with ?id= returns its status and receipt details.
- `admin.php`: password-protected incoming orders dashboard and status updates.

## Deploy
1. Create a MySQL database and database user in your hosting control panel; grant the user privileges on that database.
2. Open phpMyAdmin, select the database, import `schema.sql`. If your provider does not allow CREATE DATABASE, remove the first two SQL lines and import into the database you created.
3. Upload the contents of this folder to a private/public backend folder on PHP hosting, for example `public_html/dora-api/`.
4. In `config.php`, set the database name, username and password fallback values, OR configure environment variables `DORA_DB_HOST`, `DORA_DB_NAME`, `DORA_DB_USER`, `DORA_DB_PASS`, `DORA_ADMIN_PASSWORD`, `DORA_FRONTEND_ORIGIN`. Never put real passwords in a public GitHub repository. Prefer environment variables or a config file outside the public web root.
5. Enable HTTPS on the PHP host. Set `DORA_FRONTEND_ORIGIN=https://khushbootprajapati-dev.github.io`.
6. Set the backend URL in the GitHub repository's `config.js` to `https://YOUR-PHP-HOST/dora-api` (no trailing slash), then commit the change.
7. Test `https://YOUR-PHP-HOST/dora-api/orders.php?id=1` (it should return Order not found, not a PHP error), then place a small test order from the GitHub Pages site.
8. Open `https://YOUR-PHP-HOST/dora-api/admin.php` and sign in using DORA_ADMIN_PASSWORD.

## API
- POST `orders.php`: JSON {table_no, customer_name, phone, items:[{id,qty}]}
- GET `orders.php?id=123`: customer-safe order status/receipt response.

The server reads prices from MySQL, not from browser-supplied prices. Payment remains cash-at-counter/demo; no card/UPI payment processing is implemented. Admin password login uses PHP sessions. Use HTTPS and a strong password. For a real restaurant, add CSRF protection, rate limiting, backups and proper staff roles before public production use.
