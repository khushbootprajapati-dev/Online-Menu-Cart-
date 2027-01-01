import os, json
from io import BytesIO
from datetime import datetime
from flask import Flask, request, jsonify, render_template_string, send_file, send_from_directory, abort
from flask_sqlalchemy import SQLAlchemy
import qrcode

app=Flask(__name__)

@app.after_request
def add_cors_headers(response):
 response.headers["Access-Control-Allow-Origin"]="*"
 response.headers["Access-Control-Allow-Headers"]="Content-Type, X-Kitchen-PIN, X-Staff-PIN"
 response.headers["Access-Control-Allow-Methods"]="GET, POST, PATCH, OPTIONS"
 return response

app.config["SECRET_KEY"]=os.getenv("SECRET_KEY","local-demo-change-before-hosting")
# Use MySQL when DORA_DB_PASSWORD is configured; otherwise keep SQLite for local preview.
database_url = os.getenv("DATABASE_URL")
if database_url:
 dburl=database_url
 if dburl.startswith("postgres://"): dburl=dburl.replace("postgres://","postgresql://",1)
elif os.getenv("DORA_DB_PASSWORD"):
 from sqlalchemy.engine import URL
 dburl=URL.create(
  "mysql+pymysql",
  username=os.getenv("DORA_DB_USER","dora_user"),
  password=os.environ["DORA_DB_PASSWORD"],
  host=os.getenv("DORA_DB_HOST","127.0.0.1"),
  port=int(os.getenv("DORA_DB_PORT","3306")),
  database=os.getenv("DORA_DB_NAME","dora_restaurant")
 )
else:
 dburl="sqlite:///restaurant.db"
app.config["SQLALCHEMY_DATABASE_URI"]=dburl
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False
db=SQLAlchemy(app)

MENU=[
(1,'Margherita Pizza','Pizza',249,'Classic cheese, tomato and fresh basil.','https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=800&q=85'),
(2,'Classic Burger','Burger',179,'A juicy veggie patty with crisp lettuce.','https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=800&q=85'),
(3,'Chicken Biryani','Biryani',229,'Fragrant rice with aromatic spices.','https://qqvhlbezv15cny5h.public.blob.vercel-storage.com/recipes/chicken-biryani.jpg'),
(4,'Farmhouse Pizza','Pizza',299,'Loaded with colourful fresh vegetables.','https://images.unsplash.com/photo-1513104890138-7c749659a591?w=800&q=85'),
(5,'Crispy Burger','Burger',199,'Crunchy patty with a delicious special sauce.','https://images.unsplash.com/photo-1550547660-d9450f859349?w=800&q=85'),
(6,'Paneer Biryani','Biryani',209,'A flavourful vegetarian biryani.','https://images.pexels.com/photos/9609859/pexels-photo-9609859.jpeg?auto=compress&cs=tinysrgb&w=900'),
(7,'Creamy Alfredo Pasta','Pasta',239,'Creamy white sauce pasta with herbs.','https://images.unsplash.com/photo-1645112411341-6c4fd023714a?w=800&q=85'),
(8,'Red Sauce Pasta','Pasta',219,'Tangy tomato sauce tossed with pasta.','https://images.unsplash.com/photo-1551183053-bf91a1d81141?w=800&q=85'),
(9,'Veg Hakka Noodles','Chinese',169,'Stir-fried noodles with crunchy vegetables.','https://img.maostreetrestaurant.com/d51/2510/20250290762144.webp'),
(10,'Veg Manchurian','Chinese',189,'Crispy vegetable balls in a tasty sauce.','https://images.pexels.com/photos/28674530/pexels-photo-28674530.jpeg?auto=compress&cs=tinysrgb&w=900'),
(11,'Masala Dosa','South Indian',149,'Golden dosa served with chutney and sambar.','https://jaiindiankitchen.com/media/products/masala-dosa-jai-indian-kitchen.jpeg'),
(12,'Idli Sambar','South Indian',99,'Soft idlis with warm sambar and chutney.','https://b.zmtcdn.com/data/pictures/chains/8/21587578/3df0325dd40ec88cc4bd26d70b87e94e.jpg'),
(13,'Crispy French Fries','Snacks',109,'Golden salted fries, crisp and delicious.','https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=800&q=85'),
(14,'Paneer Tikka','Snacks',229,'Spiced paneer cubes grilled with peppers.','https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8?w=800&q=85'),
(15,'Gulab Jamun','Dessert',89,'Soft sweet dumplings in fragrant syrup.','https://images.pexels.com/photos/37294501/pexels-photo-37294501.jpeg?auto=compress&cs=tinysrgb&w=900'),
(16,'Chocolate Brownie','Dessert',129,'Rich chocolate brownie for a sweet finish.','https://images.unsplash.com/photo-1606313564200-e75d5e30476c?w=800&q=85'),
(17,'Cold Coffee','Drinks',119,'Chilled creamy coffee.','https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=800&q=85'),
(18,'Fresh Lemonade','Drinks',79,'Refreshing lemon drink served chilled.','https://commons.wikimedia.org/wiki/Special:FilePath/Glass_sparkling_lemonade.jpg?width=900'),
(19,'Veg Chow Mein','Noodles',159,'Classic street-style noodles with fresh vegetables.','https://images.pexels.com/photos/3926121/pexels-photo-3926121.jpeg?auto=compress&cs=tinysrgb&w=900'),
(20,'Schezwan Noodles','Noodles',179,'Spicy noodles tossed in bold Schezwan sauce.','https://ghydastuzabzfzpsihkb.supabase.co/storage/v1/object/public/post-images/featured/1769715562304-7pc18.png'),
(21,'Hakka Noodles','Noodles',169,'Wok-tossed noodles with crunchy vegetables.','https://www.ohmyveg.co.uk/wp-content/webp-express/webp-images/uploads/2024/08/hakka-noodles-1200x1200.jpg.webp'),
(22,'Chicken Noodles','Noodles',209,'Stir-fried noodles with chicken and vegetables.','https://www.thambiskitchen.co.uk/cdn/shop/files/ChickenNoodles.png?v=1699356513'),
(23,'Cheese Pizza','Pizza',279,'A cheesy favourite with a golden crust.','https://images.unsplash.com/photo-1571407970349-bc81e7e96d47?w=800&q=85'),
(24,'BBQ Chicken Pizza','Pizza',349,'Chicken, smoky barbecue sauce and melted cheese.','https://images.unsplash.com/photo-1513104890138-7c749659a591?w=800&q=85'),
(25,'Chicken Burger','Burger',229,'Crispy chicken patty with fresh lettuce.','https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=800&q=85'),
(26,'Paneer Butter Masala','Indian',249,'Paneer cubes in a rich creamy tomato gravy.','https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=800&q=85'),
(27,'Chole Bhature','Indian',169,'Fluffy bhature served with spicy chickpea curry.','https://dtwaeonhht2im.cloudfront.net/2f815f0942360f9b443acca4f7f3ded1.jpg'),
(28,'Veg Fried Rice','Chinese',159,'Wok-fried rice with mixed vegetables.','https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=800&q=85'),
(29,'Spring Rolls','Chinese',149,'Crispy rolls filled with seasoned vegetables.','https://snapcalorie-webflow-website.s3.us-east-2.amazonaws.com/media/food_pics_v2/medium/groente_loempia.jpg'),
(30,'Mango Milkshake','Drinks',129,'A chilled creamy mango shake.','https://images.unsplash.com/photo-1623065422902-30a2d299bbe4?w=800&q=85'),
(31,'Egg Biryani','Biryani',199,'Aromatic basmati rice with boiled eggs and fragrant biryani spices.','https://akm-img-a-in.tosshub.com/aajtak/images/story/202202/egg_biryani-sixteen_nine.png'),
(32,'Mutton Biryani','Biryani',299,'A rich, flavourful biryani with tender mutton and aromatic spices.','https://b.zmtcdn.com/data/dish_photos/dbb/a8cc612144ef1a717fc6ecfcbc421dbb.jpg'),
(33,'Vanilla Ice Cream','Ice Cream',79,'Classic creamy vanilla ice cream.','https://images.unsplash.com/photo-1570197788417-0e82375c9371?w=800&q=85'),
(34,'Chocolate Ice Cream','Ice Cream',89,'Rich and smooth chocolate ice cream.','https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=800&q=85'),
(35,'Strawberry Ice Cream','Ice Cream',89,'Sweet strawberry ice cream with fruity flavour.','https://images.unsplash.com/photo-1497034825429-c343d7c6a68f?w=800&q=85'),
(36,'Mango Ice Cream','Ice Cream',89,'Mango-flavoured creamy frozen dessert.','https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy%2Cf_auto%2Cq_auto%2Cw_300%2Ch_300%2Ce_grayscale%2Cc_fit/FOOD_CATALOG/IMAGES/CMS/2025/7/12/6acee1ae-3b64-40ec-9040-824dc60898ca_e29d51f9-99b1-46f3-8bbd-b0ac15bf2405.jpg'),
(37,'Butterscotch Ice Cream','Ice Cream',99,'Creamy butterscotch with crunchy caramel bits.','https://images.unsplash.com/photo-1505394033641-40c6ad1178d7?w=800&q=85'),
(38,'Coca-Cola','Drinks',49,'Chilled cola soft drink.','https://images.unsplash.com/photo-1554866585-cd94860890b7?w=800&q=85'),
(39,'Sprite','Drinks',49,'Chilled lemon-lime soft drink.','https://www.nutrilovers.de/cdn/shop/articles/Healthy_Sprite_1X1_a2692c5f-b843-430e-a6ec-4a55d60ac418.png?v=1778242803&width=1500'),
(40,'Fanta Orange','Drinks',49,'Refreshing orange-flavoured soft drink.','https://drinkmate-eu.com/cdn/shop/articles/Homemade_Orange_Soda_520x500_23f478e5-f0a4-4141-9e1e-89028233e507_1024x1024.webp?v=1679321968'),
(41,'Thums Up','Drinks',49,'Chilled bold cola soft drink.','https://cdn1.jiomartjcp.com/v2/catalog-cloud/jiomar/original/images/othe/egurhk/.j/pg/0000000004912973101.jpg.4a1acea2b3.jpg'),
(42,'Pepsi','Drinks',49,'Chilled classic Pepsi cola.','https://commons.wikimedia.org/wiki/Special:FilePath/Pepsi_Can.jpg?width=900'),
(43,'Rasmalai','Dessert',119,'Soft cottage-cheese patties in chilled saffron milk.','https://www.ajantasweets.com/images/carousel/ras-malai.webp'),
(44,'Jalebi','Dessert',79,'Crispy golden spirals soaked in sugar syrup.','https://upload.wikimedia.org/wikipedia/commons/thumb/e/e6/Jalebi_Sweet.jpg/960px-Jalebi_Sweet.jpg'),
(45,'Kesar Falooda','Dessert',99,'Chilled falooda with saffron, milk, vermicelli and nuts.','https://upload.wikimedia.org/wikipedia/commons/thumb/0/0b/Falooda_with_Kesar_pista.jpg/960px-Falooda_with_Kesar_pista.jpg'),
(46,'New York Cheesecake','Dessert',179,'Smooth baked cheesecake on a buttery biscuit base.','https://images.unsplash.com/photo-1524351199678-941a58a3df50?w=800&q=85'),
(47,'Chocolate Donut','Dessert',99,'Soft fluffy donut topped with rich chocolate.','https://thumb.wikimedia.org/wikipedia/commons/thumb/0/0d/Chocolate_Doughnut.jpg/960px-Chocolate_Doughnut.jpg'),
(48,'Tiramisu','Dessert',189,'Coffee-flavoured layered dessert dusted with cocoa.','https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?w=800&q=85'),
(49,'Fruit Custard','Dessert',109,'Chilled vanilla custard with seasonal fruit pieces.','https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a6/Fruit_Custard.jpg/960px-Fruit_Custard.jpg'),
(50,'Chocolate Lava Cake','Dessert',149,'Warm chocolate cake with a gooey centre.','https://images.unsplash.com/photo-1606313564200-e75d5e30476c?w=800&q=85')
]
PRODUCTS=[{"id":i,"name":n,"category":c,"price":p,"description":d,"image":img} for i,n,c,p,d,img in MENU]

class Order(db.Model):
 id=db.Column(db.Integer,primary_key=True)
 table_no=db.Column(db.Integer,nullable=False)
 customer_name=db.Column(db.String(80),nullable=False)
 phone=db.Column(db.String(20),nullable=False)
 items_json=db.Column(db.Text,nullable=False)
 total=db.Column(db.Float,nullable=False)
 payment_method=db.Column(db.String(30),nullable=False)
 status=db.Column(db.String(30),default="Received")
 created_at=db.Column(db.DateTime,default=datetime.utcnow)
class Feedback(db.Model):
 id=db.Column(db.Integer,primary_key=True)
 order_id=db.Column(db.Integer,nullable=False)
 rating=db.Column(db.Integer,nullable=False)
 comment=db.Column(db.String(500),default="")
class WaiterCall(db.Model):
 id=db.Column(db.Integer,primary_key=True)
 table_no=db.Column(db.Integer,nullable=False)
 message=db.Column(db.String(200),default="Please assist")
 status=db.Column(db.String(20),default="Pending")
 created_at=db.Column(db.DateTime,default=datetime.utcnow)

PAGE="""<!doctype html><meta name=viewport content='width=device-width,initial-scale=1'><title>DORA | Smart Restaurant</title><style>
:root{--bg:#0b0c0b;--panel:#171814;--line:#34352e;--text:#f4f0e8;--muted:#aaa99f;--hot:#f05a32;--gold:#efb75d}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(ellipse at 80% 0%,#3a2118 0,transparent 35%),var(--bg);color:var(--text);font:15px Manrope,Arial,sans-serif}header,main{padding:20px max(4%,calc((100% - 1160px)/2))}header{background:#0b0c0bed;border-bottom:1px solid #30312b;display:flex;justify-content:space-between;align-items:center;gap:15px;flex-wrap:wrap;position:sticky;top:0;z-index:3;backdrop-filter:blur(12px)}header b{font-size:23px;letter-spacing:4px}a{color:var(--gold);font-weight:bold;text-decoration:none}h1{font-size:clamp(42px,6vw,70px);line-height:1.02;letter-spacing:-2px}h2{font-size:29px}.box{background:linear-gradient(145deg,#1b1c17,#121310);border:1px solid var(--line);border-radius:20px;padding:24px;margin:20px 0;box-shadow:0 18px 45px #0004}.hero{background:linear-gradient(110deg,#251a14,#171814 65%);border-color:#60402f}.hero p,.muted{color:var(--muted);line-height:1.7}.hero h1:after{content:" DORA";color:var(--hot)}.filters{display:flex;gap:8px;flex-wrap:wrap}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}.card{background:#1a1b17;border:1px solid var(--line);border-radius:16px;overflow:hidden;transition:.22s}.card:hover{transform:translateY(-5px);border-color:#a05235}.card img{width:100%;height:165px;object-fit:cover}.pad{padding:15px}.price{color:var(--gold);font-weight:bold}button{background:var(--hot);color:white;border:0;border-radius:11px;padding:11px 16px;cursor:pointer;font-weight:bold;transition:.2s}button:hover{filter:brightness(1.15);transform:translateY(-2px)}select,input,textarea{background:#10110f;color:var(--text);border:1px solid #45463e;border-radius:9px;padding:11px;margin:6px 0;max-width:100%}.line{display:flex;justify-content:space-between;align-items:center;gap:12px;border-bottom:1px solid var(--line);padding:11px 0}.field{max-width:460px}.hero{padding:28px}.hero h1{color:var(--text)}@media(max-width:650px){header{align-items:flex-start;flex-direction:column}nav{display:flex;gap:10px;flex-wrap:wrap}.box{padding:17px}main{padding:12px}}
.btn{box-shadow:0 7px 22px #f05a3233}.hero{border-radius:24px}.filters button{background:#25251f;border:1px solid #444338}.filters button:focus{outline:2px solid var(--gold)}.card img{background:#25251f}@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important;animation:none!important;transition:none!important}}</style><header><b>DORA · SMART RESTAURANT</b><nav><a href='#menu'>Menu</a>　<a href='#cart'>Cart (<span id=count>0</span>)</a>　<a href='#track'>Track</a>　<a href='/qr'>Table QR</a>　<a href='/floor'>Floor</a>　<a href='/kitchen'>Kitchen</a></nav></header><main>
<section class='box hero'><h1>Your table. Your food. Your moment.</h1><p>Scan. Order. Enjoy. A smarter dining experience at your table.</p>Table number <select id=table><option>1</option><option>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7</option><option>8</option><option>9</option><option>10</option></select></section>
<section id=menu class=box><h2>Explore the DORA Menu</h2><div id=filters class=filters></div><br><div id=products class=grid></div></section>
<section id=cart class=box><h2>Your Cart</h2><div id=cartItems>Cart is empty.</div><h3 id=total>Total: ₹0</h3></section>
<section class=box><h2>Checkout & Confirm Order</h2><div class=field><label>Name</label><br><input id=customer placeholder='Your name'><br><label>Phone</label><br><input id=phone placeholder='Phone number'><br><label>Payment</label><br><select id=payment><option>Cash at counter</option><option>Online payment demo</option></select><p class=muted>Online payment is a demo only. No money is collected. Do not enter payment credentials.</p><button onclick=placeOrder()>Confirm Order</button><p id=orderMsg></p></div></section>
<section class=box id=waiter><h2>🔔 Call Waiter</h2><p class=muted>Need help? Send a request to restaurant staff.</p><label>Table number </label><select id=waiterTable><option>1</option><option>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7</option><option>8</option><option>9</option><option>10</option></select> <input id=waiterMessage placeholder='Optional message (e.g. need water)' maxlength=200><button onclick=sendWaiterCall()>Send Request</button><p id=waiterResult></p></section>
<section id=track class=box><h2>Order Tracking</h2><input id=trackId placeholder='Order number'><button onclick=trackOrder()>Check status</button><p id=trackResult></p></section>
<section class=box><h2>Rating & Feedback</h2><div class=field><input id=feedbackOrder type=number placeholder='Order number'><br><select id=rating><option value=5>5 - Excellent</option><option value=4>4 - Very good</option><option value=3>3 - Good</option><option value=2>2 - Okay</option><option value=1>1 - Needs improvement</option></select><br><textarea id=comment placeholder='Your feedback'></textarea><br><button onclick=sendFeedback()>Submit feedback</button><p id=feedbackMsg></p></div></section></main>
<script>
const products=__PRODUCTS__;let cart=JSON.parse(localStorage.getItem('flaskCart')||'[]'),category='All';let tableParam=new URLSearchParams(location.search).get('table');if(tableParam&&Number(tableParam)>=1&&Number(tableParam)<=10)document.getElementById('table').value=tableParam;
const categories=['All',...new Set(products.map(p=>p.category))];function money(n){return '₹'+Number(n).toFixed(2)}
function draw(){document.getElementById('filters').innerHTML=categories.map(c=>'<button onclick="category='+JSON.stringify(c)+';draw()">'+c+'</button>').join('');document.getElementById('products').innerHTML=products.filter(p=>category==='All'||p.category===category).map(p=>'<article class=card><img src="'+p.image+'" alt="'+p.name+'" onerror="this.src=\'https://placehold.co/600x400?text=Food\'"><div class=pad><h3>'+p.name+'</h3><p class=muted>'+p.description+'</p><b class=price>'+money(p.price)+'</b> <button onclick=add('+p.id+')>Add +</button></div></article>').join('');drawCart()}
function add(id){let x=cart.find(i=>i.id===id);if(x)x.qty++;else cart.push({id:id,qty:1});save()}
function qty(id,d){let x=cart.find(i=>i.id===id);if(x)x.qty+=d;cart=cart.filter(i=>i.qty>0);save()}
function save(){localStorage.setItem('flaskCart',JSON.stringify(cart));drawCart()}
function drawCart(){let sum=0;document.getElementById('count').textContent=cart.reduce((a,x)=>a+x.qty,0);document.getElementById('cartItems').innerHTML=cart.length?cart.map(i=>{let p=products.find(x=>x.id===i.id);sum+=p.price*i.qty;return '<div class=line><span>'+p.name+' × '+i.qty+'</span><span>'+money(p.price*i.qty)+' <button onclick=qty('+p.id+',-1)>−</button> <button onclick=qty('+p.id+',1)>+</button></span></div>'}).join(''):'Cart is empty.';document.getElementById('total').textContent='Total: '+money(sum)}
async function placeOrder(){if(!cart.length)return alert('Add food items first.');let data={table_no:Number(document.getElementById('table').value),customer_name:document.getElementById('customer').value.trim(),phone:document.getElementById('phone').value.trim(),payment_method:document.getElementById('payment').value,items:cart};if(!data.customer_name||!data.phone)return alert('Enter name and phone.');let r=await fetch('/api/orders',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)}),d=await r.json();if(!r.ok)return alert(d.error);document.getElementById('orderMsg').textContent='Order #'+d.id+' received. Save this number.';document.getElementById('trackId').value=d.id;document.getElementById('feedbackOrder').value=d.id;cart=[];save()}
async function sendWaiterCall(){let table_no=Number(document.getElementById('waiterTable').value),message=document.getElementById('waiterMessage').value.trim();let r=await fetch('/api/waiter-calls',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({table_no,message})}),d=await r.json();document.getElementById('waiterResult').textContent=r.ok?'Request sent! Staff will assist shortly. Request #'+d.id:d.error}
async function trackOrder(){let r=await fetch('/api/orders/'+document.getElementById('trackId').value),d=await r.json();document.getElementById('trackResult').textContent=r.ok?'Order #'+d.id+' • Table '+d.table_no+' • '+d.status:d.error}
async function sendFeedback(){let data={order_id:Number(document.getElementById('feedbackOrder').value),rating:Number(document.getElementById('rating').value),comment:document.getElementById('comment').value};let r=await fetch('/api/feedback',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)}),d=await r.json();document.getElementById('feedbackMsg').textContent=r.ok?'Thank you for your feedback.':d.error}
draw();
</script>"""
@app.get("/")
def home():
 # Serve the real DORA storefront so Flask preview matches the GitHub Pages design.
 return send_from_directory(app.root_path,"index.html")

@app.get("/<path:filename>")
def storefront_files(filename):
 # Serve only public storefront assets; never expose Python, environment or database files.
 if not filename.lower().endswith((".html",".css",".js",".png",".jpg",".jpeg",".webp",".svg",".ico")):
  abort(404)
 return send_from_directory(app.root_path,filename)
@app.get("/api/menu")
def menu_api():return jsonify(PRODUCTS)
@app.post("/api/orders")
def create_order():
 d=request.get_json(silent=True) or {};name=str(d.get("customer_name","")).strip();phone=str(d.get("phone","")).strip();table=d.get("table_no");items=d.get("items",[])
 if not name or not phone or not phone.replace("+","").replace(" ","").isdigit():return jsonify(error="Enter a valid name and phone number."),400
 if not isinstance(table,int) or table not in range(1,11) or not isinstance(items,list) or not items:return jsonify(error="Choose table 1–10 and add food."),400
 clean=[];total=0
 for item in items:
  p=next((x for x in PRODUCTS if x["id"]==item.get("id")),None);q=item.get("qty")
  if not p or not isinstance(q,int) or q<1 or q>30:return jsonify(error="Invalid cart item."),400
  clean.append({"name":p["name"],"qty":q,"price":p["price"]});total+=p["price"]*q
 method=d.get("payment_method")
 if method not in ("Cash at counter","Online payment demo"):return jsonify(error="Choose a payment option."),400
 o=Order(table_no=table,customer_name=name,phone=phone,items_json=json.dumps(clean),total=total,payment_method=method);db.session.add(o);db.session.commit()
 return jsonify(id=o.id,status=o.status,total=o.total),201
@app.get("/api/orders/<int:oid>")
def get_order(oid):
 o=db.session.get(Order,oid)
 if not o:return jsonify(error="Order not found."),404
 return jsonify(id=o.id,table_no=o.table_no,status=o.status,total=o.total,created_at=o.created_at.isoformat())
@app.post("/api/feedback")
def feedback():
 d=request.get_json(silent=True) or {};oid=d.get("order_id");rating=d.get("rating")
 if not isinstance(oid,int) or not db.session.get(Order,oid):return jsonify(error="Enter a valid order number."),400
 if not isinstance(rating,int) or rating not in range(1,6):return jsonify(error="Rating must be 1–5."),400
 db.session.add(Feedback(order_id=oid,rating=rating,comment=str(d.get("comment",""))[:500]));db.session.commit();return jsonify(message="Feedback saved."),201
@app.get("/qr/<int:n>.png")
def qr_png(n):
 if n not in range(1,11):abort(404)
 base=os.getenv("PUBLIC_BASE_URL",request.url_root.rstrip("/"));out=BytesIO();qrcode.make(base+"/?table="+str(n)).save(out,format="PNG");out.seek(0);return send_file(out,mimetype="image/png")
@app.get("/qr")
def qr_page():
 cards="".join('<article><h3>Table '+str(n)+'</h3><img width=180 src=/qr/'+str(n)+'.png></article>' for n in range(1,11))
 return render_template_string('<meta name=viewport content="width=device-width"><style>body{font-family:Arial;background:#fff7f9;padding:20px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:15px}article{background:white;padding:20px;text-align:center;border-radius:15px}</style><h1>DORA · Table QR Codes</h1><p>Print and place each QR on its matching table.</p><div class=grid>'+cards+'</div>')
@app.get("/floor")
def floor():
 return render_template_string("""<meta name=viewport content="width=device-width"><title>DORA Floor</title><style>body{background:#0b0c0b;color:#f4f0e8;font:15px Arial;padding:24px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:14px}.table{background:#191a16;border:1px solid #393a33;border-radius:16px;padding:22px;text-align:center}.table b{font-size:25px}.free{color:#64d69a}.busy{color:#f05a32}a{color:#f0b65b}</style><h1>DORA · Restaurant Floor</h1><p>Live overview of all 10 tables. Active orders are shown as occupied until marked served.</p><div class=grid id=g></div><script>async function load(){let r=await fetch("/api/floor"),d=await r.json();document.getElementById("g").innerHTML=d.map(t=>"<div class=table><b>TABLE "+t.table+"</b><p class="+(t.active?"busy":"free")+">"+(t.active?"OCCUPIED":"AVAILABLE")+"</p>"+(t.active?"Order #"+t.order_id+" · "+t.status:"Ready for guests")+"</div>").join("")}load();setInterval(load,5000)</script><p><a href="/">Back to DORA</a></p>""")
@app.get("/api/floor")
def floor_api():
 rows=Order.query.filter(Order.status!="Served").order_by(Order.created_at.desc()).all()
 active={o.table_no:o for o in rows}
 return jsonify([{"table":n,"active":n in active,"order_id":active[n].id if n in active else None,"status":active[n].status if n in active else "Available"} for n in range(1,11)])
@app.get("/staff")
def staff():
 return render_template_string("""<meta name=viewport content="width=device-width"><title>DORA Staff</title><style>body{background:#0b0c0b;color:#f4f0e8;font:15px Arial;padding:24px}.order{background:#191a16;border:1px solid #393a33;border-radius:15px;padding:18px;margin:14px 0}button,input{padding:11px;border-radius:9px;border:1px solid #444;background:#222;color:white}.hot{background:#f05a32;border:0}</style><h1>DORA · Staff Console</h1><p>Enter the kitchen PIN to view and manage incoming orders.</p><input id=pin type=password placeholder="Kitchen PIN"><button onclick=load()>Load orders</button><div id=orders></div><h2>🔔 Waiter Requests</h2><div id=waiterCalls></div><script>async function loadWaiterCalls(){let p=document.getElementById('pin').value,r=await fetch('/api/waiter-calls',{headers:{'X-Kitchen-PIN':p}}),d=await r.json();if(!r.ok)return;document.getElementById('waiterCalls').innerHTML=d.map(x=>'<div class=order><b>Table '+x.table_no+' · Request #'+x.id+'</b><p>'+x.message+'</p><b>'+x.status+'</b> '+(x.status==='Pending'?'<button onclick="finishWaiterCall('+x.id+',\''+p+'\')">Mark done</button>':'')+'</div>').join('')||'No waiter requests.'}async function finishWaiterCall(id,p){await fetch('/api/waiter-calls/'+id,{method:'PATCH',headers:{'Content-Type':'application/json','X-Kitchen-PIN':p},body:JSON.stringify({status:'Done'})});loadWaiterCalls()}async function load(){let p=document.getElementById("pin").value,r=await fetch("/api/kitchen/orders",{headers:{"X-Kitchen-PIN":p}}),d=await r.json();if(!r.ok)return alert(d.error);loadWaiterCalls();document.getElementById("orders").innerHTML=d.map(o=>"<div class=order><small>TABLE "+o.table_no+" · ORDER #"+o.id+"</small><h2>"+o.items.map(i=>i.name+" × "+i.qty).join("<br>")+"</h2><b>₹"+o.total+"</b><p>"+o.status+"</p><button class=hot onclick=change("+o.id+",\u0027"+p+"\u0027,\u0027Preparing\u0027)>Send to kitchen</button> <button onclick=change("+o.id+",\u0027"+p+"\u0027,\u0027Ready\u0027)>Mark ready</button> <button onclick=change("+o.id+",\u0027"+p+"\u0027,\u0027Served\u0027)>Served</button></div>").join("")||"No orders yet."}async function change(id,p,s){await fetch("/api/kitchen/orders/"+id,{method:"PATCH",headers:{"Content-Type":"application/json","X-Kitchen-PIN":p},body:JSON.stringify({status:s})});load()}setInterval(()=>{if(document.getElementById("pin").value){load();loadWaiterCalls()}},8000)</script>""")
def kitchen_ok():return bool(os.getenv("KITCHEN_PIN")) and request.headers.get("X-Kitchen-PIN")==os.getenv("KITCHEN_PIN")
@app.get("/kitchen")
def kitchen():
 return render_template_string("""<meta name=viewport content="width=device-width"><style>body{font-family:Arial;background:#fff7f9;padding:20px}.order{background:white;padding:15px;border-radius:14px;margin:12px 0}button,input,select{padding:10px}</style><h1>DORA · Live Kitchen</h1><input id=pin type=password placeholder="Kitchen PIN"><button onclick=loadOrders()>View orders</button><div id=orders></div><script>
async function loadOrders(){let pin=document.getElementById('pin').value,r=await fetch('/api/kitchen/orders',{headers:{'X-Kitchen-PIN':pin}}),d=await r.json();if(!r.ok)return alert(d.error);document.getElementById('orders').innerHTML=d.map(o=>'<article class=order><h2>Order #'+o.id+' • Table '+o.table_no+'</h2><p>'+o.customer_name+' • '+o.phone+'</p><p>'+o.items.map(i=>i.name+' × '+i.qty).join('<br>')+'</p><b>'+o.status+'</b><br><select id=s'+o.id+'><option>Received</option><option>Preparing</option><option>Ready</option><option>Served</option></select> <button onclick="updateStatus('+o.id+',\''+pin+'\')">Update</button></article>').join('')||'No orders yet.'}
async function updateStatus(id,pin){let status=document.getElementById('s'+id).value,r=await fetch('/api/kitchen/orders/'+id,{method:'PATCH',headers:{'Content-Type':'application/json','X-Kitchen-PIN':pin},body:JSON.stringify({status:status})}),d=await r.json();if(!r.ok)alert(d.error);else loadOrders()}</script>""")
@app.get("/api/kitchen/orders")
def kitchen_orders():
 if not kitchen_ok():return jsonify(error="Incorrect PIN or KITCHEN_PIN is not configured."),403
 rows=Order.query.order_by(Order.created_at.desc()).limit(100).all()
 return jsonify([{"id":o.id,"table_no":o.table_no,"customer_name":o.customer_name,"phone":o.phone,"items":json.loads(o.items_json),"total":o.total,"status":o.status} for o in rows])
@app.patch("/api/kitchen/orders/<int:oid>")
def update_status(oid):
 if not kitchen_ok():return jsonify(error="Kitchen access denied."),403
 status=(request.get_json(silent=True) or {}).get("status")
 if status not in ("Received","Preparing","Ready","Served"):return jsonify(error="Invalid status."),400
 o=db.session.get(Order,oid)
 if not o:return jsonify(error="Order not found."),404
 o.status=status;db.session.commit();return jsonify(id=o.id,status=o.status)
@app.post('/api/waiter-calls')
def create_waiter_call():
 d=request.get_json(silent=True) or {};table=d.get('table_no');message=str(d.get('message','Please assist')).strip()[:200] or 'Please assist'
 if not isinstance(table,int) or table not in range(1,11):return jsonify(error='Choose a valid table (1–10).'),400
 call=WaiterCall(table_no=table,message=message);db.session.add(call);db.session.commit();return jsonify(id=call.id,status=call.status),201
@app.get('/api/waiter-calls')
def list_waiter_calls():
 if not kitchen_ok():return jsonify(error='Staff access denied. Enter the kitchen PIN.'),403
 rows=WaiterCall.query.order_by(WaiterCall.created_at.desc()).limit(100).all()
 return jsonify([{'id':x.id,'table_no':x.table_no,'message':x.message,'status':x.status,'created_at':x.created_at.isoformat()} for x in rows])
@app.patch('/api/waiter-calls/<int:call_id>')
def update_waiter_call(call_id):
 if not kitchen_ok():return jsonify(error='Staff access denied.'),403
 call=db.session.get(WaiterCall,call_id)
 if not call:return jsonify(error='Request not found.'),404
 if (request.get_json(silent=True) or {}).get('status')!='Done':return jsonify(error='Invalid status.'),400
 call.status='Done';db.session.commit();return jsonify(id=call.id,status=call.status)
with app.app_context():db.create_all()



# Protected admin dashboard APIs. Configure ADMIN_PIN in the hosting environment.
def admin_ok():
 return bool(os.getenv("ADMIN_PIN")) and request.headers.get("X-Admin-PIN")==os.getenv("ADMIN_PIN")

@app.get("/api/admin/summary")
def admin_summary():
 if not admin_ok(): return jsonify(error="Admin access denied. Configure ADMIN_PIN on the server."),403
 orders=Order.query.order_by(Order.created_at.desc()).all()
 return jsonify(total_orders=len(orders),sales=round(sum(o.total for o in orders if o.status=="Served"),2),pending=sum(1 for o in orders if o.status!="Served"),orders=[{"id":o.id,"table_no":o.table_no,"customer_name":o.customer_name,"total":o.total,"status":o.status,"created_at":o.created_at.isoformat(),"items":json.loads(o.items_json)} for o in orders[:100]])

@app.get("/api/admin/feedback")
def admin_feedback():
 if not admin_ok(): return jsonify(error="Admin access denied."),403
 rows=Feedback.query.order_by(Feedback.id.desc()).limit(100).all()
 return jsonify([{"order_id":f.order_id,"rating":f.rating,"comment":f.comment} for f in rows])

if __name__=="__main__":
 app.run(host="0.0.0.0",port=int(os.getenv("PORT",5000)))
