# Online Menu Cart

A responsive restaurant menu and cart demo built with HTML, CSS and vanilla JavaScript.

## Pages
- `index.html` — home page and popular dishes
- `menu.html` — menu with Pizza, Burger and Biryani filters
- `cart.html` — add/remove items, change quantities and view total
- `checkout.html` — customer details and demo order confirmation
- `style.css` — shared responsive pink-and-white styling
- `script.js` — product data, cart and checkout logic
- `images/` — place your local food photographs here

## Run the project
Open `index.html` in a browser, or use the VS Code Live Server extension.

## How it works
Products are stored in the PRODUCTS array in `script.js`. Adding a product saves its ID and quantity in browser localStorage. The cart and checkout pages read that saved data, calculate the total, and let the user submit a demo order.

## Demo limitation
Checkout only shows a confirmation in the browser. There is no backend, database, live restaurant order, delivery tracking or payment gateway. Do not enter real payment details.

## Local food images
Sample images currently load from remote image URLs. To use your own images, upload `pizza.jpg`, `burger.jpg`, and `biryani.jpg` into `images/` and change the corresponding image paths in `script.js`.