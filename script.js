const PRODUCTS=[
{id:1,name:"Margherita Pizza",diet:"Veg",category:"Pizza",price:249,description:"Classic cheese, tomato and fresh basil.",image:"https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=800&q=85"},
{id:2,name:"Classic Burger",diet:"Veg",category:"Burger",price:179,description:"A juicy veggie patty with crisp lettuce.",image:"https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=800&q=85"},
{id:3,name:"Chicken Biryani",diet:"Non-Veg",category:"Biryani",price:229,description:"Fragrant rice with aromatic spices.",image:"https://qqvhlbezv15cny5h.public.blob.vercel-storage.com/recipes/chicken-biryani.jpg"},
{id:4,name:"Farmhouse Pizza",diet:"Veg",category:"Pizza",price:299,description:"Loaded with colourful fresh vegetables.",image:"https://images.unsplash.com/photo-1513104890138-7c749659a591?w=800&q=85"},
{id:5,name:"Crispy Burger",diet:"Veg",category:"Burger",price:199,description:"Crunchy patty with a delicious special sauce.",image:"https://images.unsplash.com/photo-1550547660-d9450f859349?w=800&q=85"},
{id:6,name:"Paneer Biryani",diet:"Veg",category:"Biryani",price:209,description:"A flavourful vegetarian biryani.",image:"https://images.pexels.com/photos/9609859/pexels-photo-9609859.jpeg?auto=compress&cs=tinysrgb&w=900"},
{id:7,name:"Creamy Alfredo Pasta",diet:"Veg",category:"Pasta",price:239,description:"Creamy white sauce pasta with herbs.",image:"https://images.unsplash.com/photo-1645112411341-6c4fd023714a?w=800&q=85"},
{id:8,name:"Red Sauce Pasta",diet:"Veg",category:"Pasta",price:219,description:"Tangy tomato sauce tossed with pasta.",image:"https://images.unsplash.com/photo-1551183053-bf91a1d81141?w=800&q=85"},
{id:9,name:"Veg Hakka Noodles",diet:"Veg",category:"Chinese",price:169,description:"Stir-fried noodles with crunchy vegetables.",image:"https://img.maostreetrestaurant.com/d51/2510/20250290762144.webp"},
{id:10,name:"Veg Manchurian",diet:"Veg",category:"Chinese",price:189,description:"Crispy vegetable balls in a tasty sauce.",image:"https://images.pexels.com/photos/28674530/pexels-photo-28674530.jpeg?auto=compress&cs=tinysrgb&w=900"},
{id:11,name:"Masala Dosa",diet:"Veg",category:"South Indian",price:149,description:"Golden dosa served with chutney and sambar.",image:"https://jaiindiankitchen.com/media/products/masala-dosa-jai-indian-kitchen.jpeg"},
{id:12,name:"Idli Sambar",diet:"Veg",category:"South Indian",price:99,description:"Soft idlis with warm sambar and chutney.",image:"https://b.zmtcdn.com/data/pictures/chains/8/21587578/3df0325dd40ec88cc4bd26d70b87e94e.jpg"},
{id:13,name:"Crispy French Fries",diet:"Veg",category:"Snacks",price:109,description:"Golden salted fries, crisp and delicious.",image:"https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=800&q=85"},
{id:14,name:"Paneer Tikka",diet:"Veg",category:"Snacks",price:229,description:"Spiced paneer cubes grilled with peppers.",image:"https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8?w=800&q=85"},
{id:15,name:"Gulab Jamun",diet:"Veg",category:"Dessert",price:89,description:"Soft sweet dumplings in fragrant syrup.",image:"https://images.pexels.com/photos/37294501/pexels-photo-37294501.jpeg?auto=compress&cs=tinysrgb&w=900"},
{id:16,name:"Chocolate Brownie",diet:"Veg",category:"Dessert",price:129,description:"Rich chocolate brownie for a sweet finish.",image:"https://images.unsplash.com/photo-1606313564200-e75d5e30476c?w=800&q=85"},
{id:17,name:"Cold Coffee",diet:"Veg",category:"Drinks",price:119,description:"Chilled creamy coffee.",image:"https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=800&q=85"},
{id:18,name:"Fresh Lemonade",diet:"Veg",category:"Drinks",price:79,description:"Refreshing lemon drink served chilled.",image:"https://commons.wikimedia.org/wiki/Special:FilePath/Glass_sparkling_lemonade.jpg?width=900"},
{id:19,name:"Veg Chow Mein",diet:"Veg",category:"Noodles",price:159,description:"Classic street-style noodles with fresh vegetables.",image:"https://images.pexels.com/photos/3926121/pexels-photo-3926121.jpeg?auto=compress&cs=tinysrgb&w=900"},
{id:20,name:"Schezwan Noodles",diet:"Veg",category:"Noodles",price:179,description:"Spicy noodles tossed in bold Schezwan sauce.",image:"https://ghydastuzabzfzpsihkb.supabase.co/storage/v1/object/public/post-images/featured/1769715562304-7pc18.png"},
{id:21,name:"Hakka Noodles",diet:"Veg",category:"Noodles",price:169,description:"Wok-tossed noodles with crunchy vegetables.",image:"https://www.ohmyveg.co.uk/wp-content/webp-express/webp-images/uploads/2024/08/hakka-noodles-1200x1200.jpg.webp"},
{id:22,name:"Chicken Noodles",diet:"Non-Veg",category:"Noodles",price:209,description:"Stir-fried noodles with chicken and vegetables.",image:"https://www.thambiskitchen.co.uk/cdn/shop/files/ChickenNoodles.png?v=1699356513"},
{id:23,name:"Cheese Pizza",diet:"Veg",category:"Pizza",price:279,description:"A cheesy favourite with a golden crust.",image:"https://images.unsplash.com/photo-1571407970349-bc81e7e96d47?w=800&q=85"},
{id:24,name:"BBQ Chicken Pizza",diet:"Non-Veg",category:"Pizza",price:349,description:"Chicken, smoky barbecue sauce and melted cheese.",image:"https://images.unsplash.com/photo-1513104890138-7c749659a591?w=800&q=85"},
{id:25,name:"Chicken Burger",diet:"Non-Veg",category:"Burger",price:229,description:"Crispy chicken patty with fresh lettuce.",image:"https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=800&q=85"},
{id:26,name:"Paneer Butter Masala",diet:"Veg",category:"Indian",price:249,description:"Paneer cubes in a rich creamy tomato gravy.",image:"https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=800&q=85"},
{id:27,name:"Chole Bhature",diet:"Veg",category:"Indian",price:169,description:"Fluffy bhature served with spicy chickpea curry.",image:"https://dtwaeonhht2im.cloudfront.net/2f815f0942360f9b443acca4f7f3ded1.jpg"},
{id:28,name:"Veg Fried Rice",diet:"Veg",category:"Chinese",price:159,description:"Wok-fried rice with mixed vegetables.",image:"https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=800&q=85"},
{id:29,name:"Spring Rolls",diet:"Veg",category:"Chinese",price:149,description:"Crispy rolls filled with seasoned vegetables.",image:"https://snapcalorie-webflow-website.s3.us-east-2.amazonaws.com/media/food_pics_v2/medium/groente_loempia.jpg"},
{id:30,name:"Mango Milkshake",diet:"Veg",category:"Drinks",price:129,description:"A chilled creamy mango shake.",image:"https://images.unsplash.com/photo-1623065422902-30a2d299bbe4?w=800&q=85"},
{id:31,name:"Egg Biryani",diet:"Non-Veg",category:"Biryani",price:199,description:"Aromatic basmati rice with boiled eggs and fragrant biryani spices.",image:"https://akm-img-a-in.tosshub.com/aajtak/images/story/202202/egg_biryani-sixteen_nine.png"},
{id:32,name:"Mutton Biryani",diet:"Non-Veg",category:"Biryani",price:299,description:"A rich, flavourful biryani with tender mutton and aromatic spices.",image:"https://b.zmtcdn.com/data/dish_photos/dbb/a8cc612144ef1a717fc6ecfcbc421dbb.jpg"}
,{id:33,name:"Vanilla Ice Cream",diet:"Veg",category:"Ice Cream",price:79,description:"Classic creamy vanilla ice cream.",image:"https://images.unsplash.com/photo-1570197788417-0e82375c9371?w=800&q=85"}
,{id:34,name:"Chocolate Ice Cream",diet:"Veg",category:"Ice Cream",price:89,description:"Rich and smooth chocolate ice cream.",image:"https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=800&q=85"}
,{id:35,name:"Strawberry Ice Cream",diet:"Veg",category:"Ice Cream",price:89,description:"Sweet strawberry ice cream with fruity flavour.",image:"https://images.unsplash.com/photo-1497034825429-c343d7c6a68f?w=800&q=85"}
,{id:36,name:"Mango Ice Cream",diet:"Veg",category:"Ice Cream",price:89,description:"Mango-flavoured creamy frozen dessert.",image:"https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy%2Cf_auto%2Cq_auto%2Cw_300%2Ch_300%2Ce_grayscale%2Cc_fit/FOOD_CATALOG/IMAGES/CMS/2025/7/12/6acee1ae-3b64-40ec-9040-824dc60898ca_e29d51f9-99b1-46f3-8bbd-b0ac15bf2405.jpg"}
,{id:37,name:"Butterscotch Ice Cream",diet:"Veg",category:"Ice Cream",price:99,description:"Creamy butterscotch with crunchy caramel bits.",image:"https://images.unsplash.com/photo-1505394033641-40c6ad1178d7?w=800&q=85"}
,{id:38,name:"Coca-Cola",diet:"Veg",category:"Drinks",price:49,description:"Chilled cola soft drink.",image:"https://images.unsplash.com/photo-1554866585-cd94860890b7?w=800&q=85"}
,{id:39,name:"Sprite",diet:"Veg",category:"Drinks",price:49,description:"Chilled lemon-lime soft drink.",image:"https://www.nutrilovers.de/cdn/shop/articles/Healthy_Sprite_1X1_a2692c5f-b843-430e-a6ec-4a55d60ac418.png?v=1778242803&width=1500"}
,{id:40,name:"Fanta Orange",diet:"Veg",category:"Drinks",price:49,description:"Refreshing orange-flavoured soft drink.",image:"https://drinkmate-eu.com/cdn/shop/articles/Homemade_Orange_Soda_520x500_23f478e5-f0a4-4141-9e1e-89028233e507_1024x1024.webp?v=1679321968"}
,{id:41,name:"Thums Up",diet:"Veg",category:"Drinks",price:49,description:"Chilled bold cola soft drink.",image:"https://cdn1.jiomartjcp.com/v2/catalog-cloud/jiomar/original/images/othe/egurhk/.j/pg/0000000004912973101.jpg.4a1acea2b3.jpg"},{id:42,name:"Pepsi",diet:"Veg",category:"Drinks",price:49,description:"Chilled classic Pepsi cola.",image:"https://commons.wikimedia.org/wiki/Special:FilePath/Pepsi_Can.jpg?width=900"}
,{id:43,name:"Rasmalai",diet:"Veg",category:"Dessert",price:119,description:"Soft cottage-cheese patties in chilled saffron milk.",image:"https://www.ajantasweets.com/images/carousel/ras-malai.webp"}
,{id:44,name:"Jalebi",diet:"Veg",category:"Dessert",price:79,description:"Crispy golden spirals soaked in sugar syrup.",image:"https://arorasweets.co.in/images/jalebi.webp"}
,{id:45,name:"Kesar Kulfi",diet:"Veg",category:"Dessert",price:99,description:"Traditional creamy kulfi with a hint of saffron.",image:"https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy%2Cf_auto%2Cq_auto/FOOD_CATALOG/IMAGES/CMS/2025/12/17/094404e1-d60c-469e-9ee3-3b74dcb7e510_2887b9fb-a44f-44e3-a3f7-8b6b6bfef654.jpg}
,{id:46,name:"New York Cheesecake",diet:"Veg",category:"Dessert",price:179,description:"Smooth baked cheesecake on a buttery biscuit base.",image:"https://images.unsplash.com/photo-1524351199678-941a58a3df50?w=800&q=85"}
,{id:47,name:"Chocolate Donut",diet:"Veg",category:"Dessert",price:99,description:"Soft fluffy donut topped with rich chocolate.",image:"https://snapcalorie-webflow-website.s3.us-east-2.amazonaws.com/media/food_pics_v2/medium/frosted_chocolate_donut.jpg"}
,{id:48,name:"Tiramisu",diet:"Veg",category:"Dessert",price:189,description:"Coffee-flavoured layered dessert dusted with cocoa.",image:"https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?w=800&q=85"}
,{id:49,name:"Fruit Custard",diet:"Veg",category:"Dessert",price:109,description:"Chilled vanilla custard with seasonal fruit pieces.",image:"https://static.wixstatic.com/media/a27d24_30e1ab9abf6d4493a2c8a0fd9042c2b0~mv2.jpg/v1/fill/w_980%2Ch_982%2Cal_c%2Cq_85%2Cusm_0.66_1.00_0.01%2Cenc_auto/a27d24_30e1ab9abf6d4493a2c8a0fd9042c2b0~mv2.jpg}
,{id:50,name:"Chocolate Lava Cake",diet:"Veg",category:"Dessert",price:149,description:"Warm chocolate cake with a gooey centre.",image:"https://images.unsplash.com/photo-1606313564200-e75d5e30476c?w=800&q=85"}];
const CART_KEY="doraCart",money=n=>"₹"+Number(n).toFixed(2);
function getCart(){try{return JSON.parse(localStorage.getItem(CART_KEY))||[]}catch{return[]}}
function saveCart(cart){localStorage.setItem(CART_KEY,JSON.stringify(cart));updateCartCount()}
function updateCartCount(){const cart=getCart(),count=cart.reduce((s,i)=>s+i.qty,0),total=subtotalOf(cart);document.querySelectorAll(".cart-count").forEach(e=>e.textContent=count);const quick=document.getElementById("menu-quick-cart");if(quick){quick.hidden=count===0;const qcount=document.getElementById("quick-cart-count"),qtotal=document.getElementById("quick-cart-total");if(qcount)qcount.textContent=count+" item"+(count===1?"":"s");if(qtotal)qtotal.textContent=money(total)}}
function showToast(message){const toast=document.querySelector(".toast");if(!toast)return;toast.textContent=message;toast.classList.add("show");clearTimeout(window.toastTimer);window.toastTimer=setTimeout(()=>toast.classList.remove("show"),1900)}
function addToCart(id,button){const cart=getCart(),item=cart.find(p=>p.id===id);if(item)item.qty++;else cart.push({id,qty:1});saveCart(cart);if(button){button.classList.add("added");button.textContent="Added ✓";setTimeout(()=>{button.classList.remove("added");button.textContent="Add to cart +"},1100)}showToast("Added to your cart ♡")}
function changeQty(id,delta){const cart=getCart(),item=cart.find(p=>p.id===id);if(item)item.qty+=delta;saveCart(cart.filter(p=>p.qty>0));renderCart();renderCheckoutSummary()}
function removeItem(id){saveCart(getCart().filter(p=>p.id!==id));renderCart();renderCheckoutSummary();showToast("Item removed")}
function productCard(p){return `<article class="product-card"><div class="product-image-wrap"><img src="${p.image}" alt="${p.name}" loading="lazy" data-food-image><span class="image-heart">♡</span></div><div class="product-info"><div class="product-top"><h3>${p.name}</h3><span class="price">${money(p.price)}</span></div><p>${p.description}</p><div class="product-actions"><span class="tag">${p.category}</span><button class="btn btn-primary btn-small" onclick="addToCart(${p.id},this)">Add to cart +</button></div></div></article>`}
function renderProducts(root,items){
 if(!root)return;
 if(!items.length){
  root.innerHTML='<div class="empty-state"><div class="empty-icon">🍽️</div><h3>No dishes found</h3><p>Try another category or search term.</p></div>';
  return;
 }
 root.innerHTML=items.map(productCard).join("");
 root.querySelectorAll(".product-card").forEach(card=>card.classList.add("visible"));
 attachImageFallbacks(root);
}
function attachImageFallbacks(root=document){root.querySelectorAll("img[data-food-image]").forEach(img=>{img.addEventListener("error",function(){this.onerror=null;this.src="https://placehold.co/800x500/202721/e9b76b?text=DORA+FOOD";},{once:true});});}
function subtotalOf(cart){return cart.reduce((s,i)=>{const p=PRODUCTS.find(x=>x.id===i.id);return s+(p?p.price*i.qty:0)},0)}
function renderCart(){const root=document.getElementById("cart-items");if(!root)return;const cart=getCart().filter(i=>PRODUCTS.some(p=>p.id===i.id)),summary=document.getElementById("cart-summary");if(!cart.length){root.innerHTML='<div class="empty-state"><div class="empty-icon">🛍️</div><h3>Your cart is waiting for treats</h3><p>It is looking a little empty in here. Find something delicious!</p><a class="btn btn-primary" href="menu.html">Explore the menu →</a></div>';summary.hidden=true;return}summary.hidden=false;root.innerHTML=cart.map(i=>{const p=PRODUCTS.find(x=>x.id===i.id);return `<article class="cart-row"><img src="${p.image}" alt="${p.name}"><div class="cart-product"><h3>${p.name}</h3><p>${money(p.price)} each</p></div><div class="quantity"><button aria-label="Decrease ${p.name}" onclick="changeQty(${p.id},-1)">−</button><strong>${i.qty}</strong><button aria-label="Increase ${p.name}" onclick="changeQty(${p.id},1)">+</button></div><strong class="row-total">${money(p.price*i.qty)}</strong><button class="remove-btn" onclick="removeItem(${p.id})" aria-label="Remove ${p.name}">Remove</button></article>`}).join("");const total=subtotalOf(cart);document.getElementById("cart-subtotal").textContent=money(total);document.getElementById("cart-total").textContent=money(total);attachImageFallbacks(root)}
function renderCheckoutSummary(){const root=document.getElementById("checkout-summary");if(!root)return;const cart=getCart().filter(i=>PRODUCTS.some(p=>p.id===i.id));if(!cart.length){root.innerHTML='<p class="muted">Your cart is empty. <a class="text-link" href="menu.html">Browse the menu</a>.</p>';const form=document.getElementById("checkout-form");if(form)form.hidden=true;return}root.innerHTML=cart.map(i=>{const p=PRODUCTS.find(x=>x.id===i.id);return `<div class="summary-line"><span>${p.name} × ${i.qty}</span><strong>${money(p.price*i.qty)}</strong></div>`}).join("")+`<div class="summary-line total"><span>Total</span><span>${money(subtotalOf(cart))}</span></div>`}
function escapeHtml(v){return String(v).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]))}
async function placeOrder(e){
 e.preventDefault();
 const cart=getCart().filter(i=>PRODUCTS.some(p=>p.id===i.id));
 if(!cart.length)return;
 const data=new FormData(e.currentTarget),tableNo=Number(sessionStorage.getItem("doraTableNo")||data.get("table_no")||new URLSearchParams(location.search).get("table")||"1");
 const payload={table_no:tableNo,customer_name:String(data.get("name")||"").trim(),phone:String(data.get("phone")||"").trim(),payment_method:"Cash at counter",items:cart};
 const panel=document.getElementById("checkout-panel");
 const submit=e.currentTarget.querySelector('button[type="submit"]');
 if(submit){submit.disabled=true;submit.textContent="Placing order…"}
 try{
  const apiBase=(window.DORA_API_BASE||"").replace(new RegExp("/+$"),"");
  const response=await fetch(apiBase+"/api/orders",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});
  const result=await response.json();
  if(!response.ok)throw new Error(result.error||"Order could not be placed.");
  const items=cart.map(i=>{const p=PRODUCTS.find(x=>x.id===i.id);return {name:p.name,qty:i.qty,price:p.price}}),total=items.reduce((sum,i)=>sum+i.qty*i.price,0);
  localStorage.setItem("doraLastOrder",JSON.stringify({id:result.id,tableNo,total,items,name:payload.customer_name}));
  panel.innerHTML=`<div class="success"><div class="success-icon">✓</div><span class="eyebrow">ORDER CONFIRMED</span><h2>Thank you, ${escapeHtml(payload.customer_name)}!</h2><p class="muted">Your order has been sent to DORA.</p><div class="order-number">Order #${result.id} · Table ${tableNo}</div><div class="receipt-lines">${items.map(i=>`<p>${escapeHtml(i.name)} × ${i.qty} <strong>${money(i.price*i.qty)}</strong></p>`).join("")}<hr><p><strong>Total</strong><strong>${money(total)}</strong></p></div><p class="muted">Status: ${escapeHtml(result.status||"Received")}</p><button class="btn btn-primary" type="button" onclick="window.print()">Print bill</button> <a class="btn btn-primary" href="track.html?order=${result.id}">Track order</a></div>`;
  localStorage.removeItem(CART_KEY);updateCartCount();
 }catch(error){
  if(submit){submit.disabled=false;submit.textContent="Place order →"}
  const message=location.hostname.endsWith("github.io")?"Live ordering needs the Flask backend to be deployed and connected. Your cart is safe; no demo order was created.":error.message;
  showToast(message);const notice=document.getElementById("order-error");if(notice)notice.textContent=message;else panel.insertAdjacentHTML("afterbegin",'<p id="order-error" class="notice" role="alert"></p>'),document.getElementById("order-error").textContent=message;
 }
}
document.addEventListener("DOMContentLoaded",()=>{updateCartCount();document.querySelectorAll(".current-year").forEach(e=>e.textContent=new Date().getFullYear());const toggle=document.querySelector(".menu-toggle"),nav=document.querySelector(".main-nav");toggle?.addEventListener("click",()=>{const open=nav.classList.toggle("open");toggle.setAttribute("aria-expanded",String(open));toggle.textContent=open?"×":"☰"});renderProducts(document.getElementById("featured-products"),PRODUCTS.slice(0,3));const menuRoot=document.getElementById("menu-products");if(menuRoot){let category="All",diet="All";const refresh=()=>{const term=(document.getElementById("menu-search")?.value||"").trim().toLowerCase();const filtered=PRODUCTS.filter(p=>(diet==="All"||p.diet===diet)&&(category==="All"||p.category===category)&&(`${p.name} ${p.description} ${p.category}`.toLowerCase().includes(term)));renderProducts(menuRoot,filtered);const count=document.getElementById("result-count");if(count)count.textContent=`${filtered.length} delicious choice${filtered.length===1?"":"s"}`};document.querySelectorAll(".diet-btn").forEach(b=>b.addEventListener("click",()=>{document.querySelectorAll(".diet-btn").forEach(x=>x.classList.remove("active"));b.classList.add("active");diet=b.dataset.diet;refresh()}));document.querySelectorAll(".filter-btn").forEach(b=>b.addEventListener("click",()=>{document.querySelectorAll(".filter-btn").forEach(x=>x.classList.remove("active"));b.classList.add("active");category=b.dataset.category;refresh()}));document.getElementById("menu-search")?.addEventListener("input",refresh);refresh()}renderCart();renderCheckoutSummary();document.getElementById("checkout-form")?.addEventListener("submit",placeOrder);if("IntersectionObserver"in window){const observer=new IntersectionObserver(entries=>entries.forEach(entry=>{if(entry.isIntersecting){entry.target.classList.add("visible");observer.unobserve(entry.target)}}),{threshold:.12});document.querySelectorAll(".reveal,.product-card,.step-card").forEach(el=>observer.observe(el))}else document.querySelectorAll(".reveal,.product-card,.step-card").forEach(el=>el.classList.add("visible"))});
/* DORA QR table detection: a table QR opens menu.html?table=1..10 */
(function(){
 const params=new URLSearchParams(location.search),raw=params.get("table");
 const parsed=Number(raw);
 if(Number.isInteger(parsed)&&parsed>=1&&parsed<=10)sessionStorage.setItem("doraTableNo",String(parsed));
 const table=Number(sessionStorage.getItem("doraTableNo")||0);
 if(!table)return;
 document.addEventListener("DOMContentLoaded",()=>{
  const hero=document.querySelector(".page-hero");
  if(hero&&!document.getElementById("dora-table-badge")){
   const badge=document.createElement("div");badge.id="dora-table-badge";badge.className="notice";badge.textContent="You are ordering from Table "+table+" · QR detected";
   hero.appendChild(badge);
  }
 });
})();
(function(){document.addEventListener("DOMContentLoaded",()=>{const params=new URLSearchParams(location.search),raw=params.get("table"),n=Number(raw);if(Number.isInteger(n)&&n>=1&&n<=10)sessionStorage.setItem("doraTableNo",String(n));const table=Number(sessionStorage.getItem("doraTableNo")||0),select=document.getElementById("table_no"),badge=document.getElementById("dora-table-badge");if(table&&select){select.value=String(table);if(badge){badge.hidden=false;badge.textContent="QR detected · Your table is Table "+table;}}});})();
/* DORA welcome intro on home page, shown once per browser session */
document.addEventListener("DOMContentLoaded",()=>{
 if(location.pathname.endsWith("/")||location.pathname.endsWith("/index.html")){
  if(!sessionStorage.getItem("doraIntroSeen")){
   const intro=document.createElement("div");intro.className="dora-intro";intro.setAttribute("aria-label","Welcome to DORA");
   intro.innerHTML='<div class="dora-intro-inner"><div class="dora-intro-mark">D</div><div class="dora-intro-title">DORA</div><div class="dora-intro-sub">SMART RESTAURANT</div><div class="dora-intro-line"></div></div>';
   document.body.appendChild(intro);
   window.setTimeout(()=>{intro.classList.add("hide");sessionStorage.setItem("doraIntroSeen","1");window.setTimeout(()=>intro.remove(),800)},1700);
  }
 }
});
