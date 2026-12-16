import os, json
from io import BytesIO
from datetime import datetime
from flask import Flask, request, jsonify, render_template_string, send_file, abort
from flask_sqlalchemy import SQLAlchemy
import qrcode

app=Flask(__name__)
app.config["SECRET_KEY"]=os.getenv("SECRET_KEY","local-demo-change-before-hosting")
dburl=os.getenv("DATABASE_URL","sqlite:///restaurant.db")
if dburl.startswith("postgres://"): dburl=dburl.replace("postgres://","postgresql://",1)
app.config["SQLALCHEMY_DATABASE_URI"]=dburl
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False
db=SQLAlchemy(app)

MENU=[
(1,"Margherita Pizza","Pizza",249,"Cheese, tomato and basil","https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=800"),
(2,"Farmhouse Pizza","Pizza",299,"Loaded with vegetables","https://images.unsplash.com/photo-1513104890138-7c749659a591?w=800"),
(3,"Veg Burger","Burger",179,"Veg patty and crisp lettuce","https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=800"),
(4,"Chicken Burger","Burger",229,"Crispy chicken patty","https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=800"),
(5,"Chicken Biryani","Biryani",229,"Fragrant rice and spices","https://images.unsplash.com/photo-1563379091339-03246963d96c?w=800"),
(6,"Paneer Biryani","Biryani",209,"Vegetarian biryani","https://images.unsplash.com/photo-1642821373181-696a54913e93?w=800"),
(7,"Veg Chow Mein","Noodles",159,"Street-style veg noodles","https://images.unsplash.com/photo-1585032226651-759b368d7246?w=800"),
(8,"Schezwan Noodles","Noodles",179,"Spicy Schezwan noodles","https://images.unsplash.com/photo-1585032226651-759b368d7246?w=800"),
(9,"Hakka Noodles","Noodles",169,"Wok-tossed noodles","https://images.unsplash.com/photo-1612929633738-8fe44f7ec841?w=800"),
(10,"Chicken Noodles","Noodles",209,"Chicken stir-fried noodles","https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=800"),
(11,"Alfredo Pasta","Pasta",239,"Creamy white sauce pasta","https://images.unsplash.com/photo-1645112411341-6c4fd023714a?w=800"),
(12,"Red Sauce Pasta","Pasta",219,"Tangy tomato pasta","https://images.unsplash.com/photo-1551183053-bf91a1d81141?w=800"),
(13,"Veg Manchurian","Chinese",189,"Vegetable balls in sauce","https://images.unsplash.com/photo-1625398407796-82650a8c135f?w=800"),
(14,"Veg Fried Rice","Chinese",159,"Fried rice with vegetables","https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=800"),
(15,"Masala Dosa","South Indian",149,"Dosa with chutney and sambar","https://images.unsplash.com/photo-1589301760014-d929f3979dbc?w=800"),
(16,"Idli Sambar","South Indian",99,"Soft idlis and sambar","https://images.unsplash.com/photo-1589301760014-d929f3979dbc?w=800"),
(17,"Paneer Butter Masala","Indian",249,"Paneer in tomato gravy","https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=800"),
(18,"Chole Bhature","Indian",169,"Bhature with chickpea curry","https://images.unsplash.com/photo-1626132647523-66f5bf380027?w=800"),
(19,"French Fries","Snacks",109,"Golden crispy fries","https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=800"),
(20,"Paneer Tikka","Snacks",229,"Grilled paneer cubes","https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8?w=800"),
(21,"Gulab Jamun","Dessert",89,"Sweet dumplings in syrup","https://images.unsplash.com/photo-1666190092159-3f9c4b3b5a4b?w=800"),
(22,"Chocolate Brownie","Dessert",129,"Rich chocolate brownie","https://images.unsplash.com/photo-1606313564200-e75d5e30476c?w=800"),
(23,"Cold Coffee","Drinks",119,"Chilled creamy coffee","https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=800"),
(24,"Fresh Lemonade","Drinks",79,"Refreshing lemon drink","https://images.unsplash.com/photo-1513558161293-cdaf765edfd4?w=800")]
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

PAGE="""<!doctype html><meta name=viewport content='width=device-width,initial-scale=1'><title>Online Menu Cart</title><style>
body{margin:0;background:#fff7f9;color:#30252b;font:16px Arial}header,main{padding:18px max(5%,calc((100% - 1100px)/2))}header{background:white;display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px}a{color:#d94f79;font-weight:bold}h1{font-size:42px}.box{background:white;border:1px solid #f1dfe5;border-radius:18px;padding:20px;margin:18px 0}.hero{background:#ffe7ee}.filters{display:flex;gap:8px;flex-wrap:wrap}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px}.card{border:1px solid #f1dfe5;border-radius:14px;overflow:hidden}.card img{width:100%;height:145px;object-fit:cover}.pad{padding:12px}button{background:#e85e87;color:white;border:0;border-radius:22px;padding:10px 15px;cursor:pointer}select,input,textarea{padding:11px;border:1px solid #f1dfe5;border-radius:8px;margin:6px 0;max-width:100%}.line{display:flex;justify-content:space-between;border-bottom:1px solid #f1dfe5;padding:10px 0}.price{color:#d94f79;font-weight:bold}.muted{color:#766b70}.field{max-width:450px}
</style><header><b>🍽️ Online Menu Cart</b><nav><a href='#menu'>Menu</a>　<a href='#cart'>Cart (<span id=count>0</span>)</a>　<a href='#track'>Track</a>　<a href='/qr'>Table QR</a>　<a href='/kitchen'>Kitchen</a></nav></header><main>
<section class='box hero'><h1>Good food, right to your table.</h1><p>Scan your table QR, select food and send the order to the kitchen.</p>Table number <select id=table><option>1</option><option>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7</option><option>8</option><option>9</option><option>10</option></select></section>
<section id=menu class=box><h2>Digital Food Menu</h2><div id=filters class=filters></div><br><div id=products class=grid></div></section>
<section id=cart class=box><h2>Your Cart</h2><div id=cartItems>Cart is empty.</div><h3 id=total>Total: ₹0</h3></section>
<section class=box><h2>Checkout & Confirm Order</h2><div class=field><label>Name</label><br><input id=customer placeholder='Your name'><br><label>Phone</label><br><input id=phone placeholder='Phone number'><br><label>Payment</label><br><select id=payment><option>Cash at counter</option><option>Online payment demo</option></select><p class=muted>Online payment is a demo only. No money is collected. Do not enter payment credentials.</p><button onclick=placeOrder()>Confirm Order</button><p id=orderMsg></p></div></section>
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
async function trackOrder(){let r=await fetch('/api/orders/'+document.getElementById('trackId').value),d=await r.json();document.getElementById('trackResult').textContent=r.ok?'Order #'+d.id+' • Table '+d.table_no+' • '+d.status:d.error}
async function sendFeedback(){let data={order_id:Number(document.getElementById('feedbackOrder').value),rating:Number(document.getElementById('rating').value),comment:document.getElementById('comment').value};let r=await fetch('/api/feedback',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)}),d=await r.json();document.getElementById('feedbackMsg').textContent=r.ok?'Thank you for your feedback.':d.error}
draw();
</script>"""
@app.get("/")
def home():
 return render_template_string(PAGE.replace("__PRODUCTS__",json.dumps(PRODUCTS)))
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
 return jsonify(id=o.id,table_no=o.table_no,status=o.status,total=o.total)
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
 return render_template_string('<meta name=viewport content="width=device-width"><style>body{font-family:Arial;background:#fff7f9;padding:20px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:15px}article{background:white;padding:20px;text-align:center;border-radius:15px}</style><h1>Table QR Codes</h1><p>Print and place each QR on its matching table.</p><div class=grid>'+cards+'</div>')
def kitchen_ok():return bool(os.getenv("KITCHEN_PIN")) and request.headers.get("X-Kitchen-PIN")==os.getenv("KITCHEN_PIN")
@app.get("/kitchen")
def kitchen():
 return render_template_string("""<meta name=viewport content="width=device-width"><style>body{font-family:Arial;background:#fff7f9;padding:20px}.order{background:white;padding:15px;border-radius:14px;margin:12px 0}button,input,select{padding:10px}</style><h1>Kitchen Dashboard</h1><input id=pin type=password placeholder="Kitchen PIN"><button onclick=loadOrders()>View orders</button><div id=orders></div><script>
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
with app.app_context():db.create_all()
if __name__=="__main__":app.run(host="0.0.0.0",port=int(os.getenv("PORT",5000)))
