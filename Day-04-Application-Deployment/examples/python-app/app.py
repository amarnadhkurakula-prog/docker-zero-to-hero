"""Pocket — a mobile-first smartphone store built with Python and Flask."""
import os
import hmac
import secrets
from flask import Flask, render_template_string, request, redirect, url_for, session, flash, abort

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

# Illustrative catalogue, not actual products, prices or stock.
products = [
    {"id": 1, "name": "Pocket Air", "category": "Everyday", "price": 14999, "storage": "128 GB", "display": "6.4-inch", "color": "Graphite", "image": "https://images.unsplash.com/photo-1629494893504-d41e26a02631?auto=format&fit=crop&w=700&q=85"},
    {"id": 2, "name": "Pocket Pro", "category": "Flagship", "price": 42999, "storage": "256 GB", "display": "6.7-inch", "color": "Silver", "image": "https://images.unsplash.com/photo-1632582593898-949a5f8d76df?auto=format&fit=crop&w=700&q=85"},
    {"id": 3, "name": "Pocket Duo", "category": "Flagship", "price": 58999, "storage": "256 GB", "display": "Foldable", "color": "Pearl", "image": "https://images.unsplash.com/photo-1742108273412-7e020daf956f?auto=format&fit=crop&w=700&q=85"},
    {"id": 4, "name": "Pocket Lite", "category": "Everyday", "price": 9999, "storage": "64 GB", "display": "6.1-inch", "color": "Cloud", "image": "https://images.unsplash.com/photo-1556656793-08538906a9f8?auto=format&fit=crop&w=700&q=85"},
]
by_id = {p["id"]: p for p in products}

@app.template_filter("rupees")
def rupees(n):
    return f"₹{n:,}"

def cart_items():
    return [(by_id[int(k)], qty) for k, qty in session.get("cart", {}).items()
            if k.isdigit() and int(k) in by_id and isinstance(qty, int) and 0 < qty <= 20]

def csrf_token():
    if "csrf" not in session:
        session["csrf"] = secrets.token_urlsafe(32)
    return session["csrf"]

@app.before_request
def check_csrf():
    if request.method == "POST":
        if not hmac.compare_digest(request.form.get("csrf", ""), session.get("csrf", "!")):
            abort(400)

@app.get("/")
def home():
    category = request.args.get("category", "All")
    query = request.args.get("q", "").strip().lower()
    sort = request.args.get("sort", "featured")
    visible = [p for p in products
               if (category == "All" or p["category"] == category)
               and query in (p["name"] + " " + p["storage"] + " " + p["category"]).lower()]
    if sort == "low":
        visible.sort(key=lambda p: p["price"])
    elif sort == "high":
        visible.sort(key=lambda p: p["price"], reverse=True)
    items = cart_items()
    return render_template_string(PAGE, products=visible, category=category,
                                  q=request.args.get("q", ""), sort=sort, items=items,
                                  count=sum(qty for _, qty in items),
                                  total=sum(p["price"] * qty for p, qty in items),
                                  csrf=csrf_token(), show_cart=request.args.get("cart") == "1")

@app.post("/cart/<int:product_id>/<action>")
def cart_action(product_id, action):
    if product_id not in by_id or action not in ("add", "minus", "remove"):
        abort(404)
    cart = {str(p["id"]): qty for p, qty in cart_items()}
    key = str(product_id)
    qty = cart.get(key, 0)
    if action == "add":
        cart[key] = min(qty + 1, 20)
        flash("Added to your bag." if qty < 20 else "Maximum quantity reached.")
    elif action == "minus":
        if qty > 1:
            cart[key] = qty - 1
        else:
            cart.pop(key, None)
    else:
        cart.pop(key, None)
    session["cart"] = cart
    if request.form.get("from_cart") == "1":
        return redirect(url_for("home", cart=1))
    return redirect(url_for("home", category=request.form.get("category", "All"),
                            q=request.form.get("q", ""), sort=request.form.get("sort", "featured")) + "#products")

@app.post("/checkout")
def checkout():
    if cart_items():
        session["cart"] = {}
        flash("Demo order placed! No payment was taken.")
    else:
        flash("Your bag is empty.")
    return redirect(url_for("home", cart=1))

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Pocket — Find your next phone</title>
<style>
:root{--bg:#f5f6f9;--text:#182139;--line:#e3e7f0;--surface:white;--muted:#637087;--accent:#5441d9}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:90px}
body{margin:0;color:var(--text);background:var(--bg);font:16px/1.5 system-ui,Segoe UI,sans-serif}
body.dark{--bg:#111827;--text:#f5f7ff;--line:#34415a;--surface:#202d42;--muted:#b8c3d4;--accent:#a8a1ff}
a{color:inherit;text-decoration:none}button,input,select{font:inherit}button{cursor:pointer}
.wrap{width:min(1100px,92%);margin:auto}header{background:var(--surface);position:sticky;top:0;z-index:5;border-bottom:1px solid var(--line)}
.nav{height:72px;display:flex;align-items:center;justify-content:space-between;gap:16px}
.brand{font-size:28px;font-weight:850;letter-spacing:-1.6px}.brand span{color:var(--accent)}
.nav-right{display:flex;align-items:center;gap:8px}.btn{display:inline-flex;align-items:center;justify-content:center;border:0;border-radius:11px;padding:12px 19px;font-weight:750;background:#5441d9;color:white;font-size:14px;transition:transform .2s}.btn:hover{transform:translateY(-2px)}.ghost{background:var(--surface);color:var(--text);border:1px solid var(--line)}
.icon{border:1px solid var(--line);border-radius:10px;background:var(--surface);color:var(--text);padding:10px 12px;font-size:18px}
.hero{margin-top:25px;border-radius:22px;background:#202650;overflow:hidden;display:grid;grid-template-columns:1fr 1fr;color:white;min-height:340px}
.hero-copy{padding:44px;align-self:center}.hero-copy small{font-weight:750;color:#c3baff;letter-spacing:1.5px}
h1{font-size:clamp(42px,5.3vw,70px);line-height:1.03;letter-spacing:-.06em;margin:14px 0}
.hero p{color:#d3d7e8;margin:0 0 24px}.hero img{width:100%;height:100%;object-fit:cover;min-height:280px}
h2{font-size:32px;letter-spacing:-1px;margin-bottom:4px}.intro{color:var(--muted);margin-top:0}
.filters{display:flex;gap:10px;flex-wrap:wrap;margin:18px 0 22px}.filters input,.filters select{background:var(--surface);color:var(--text);border:1px solid var(--line);border-radius:10px;padding:12px;min-width:0}
.filters input{flex:1;min-width:150px}.catalog{display:grid;grid-template-columns:repeat(4,1fr);gap:15px}
.card{border:1px solid var(--line);border-radius:17px;overflow:hidden;background:var(--surface);box-shadow:0 6px 20px #202c4310;transition:transform .2s}
.card:hover{transform:translateY(-4px)}.photo{height:200px;background:#e0e6ee}.photo img{width:100%;height:100%;object-fit:cover;display:block}
.info{padding:18px}.category{font-size:12px;color:var(--accent);font-weight:800;text-transform:uppercase;letter-spacing:.6px}
h3{font-size:20px;letter-spacing:-.4px;margin:4px 0}.spec{color:var(--muted);font-size:14px;margin:4px 0 12px}
.price{font-size:25px;font-weight:800;letter-spacing:-.8px;margin:8px 0 15px}.card form .btn{width:100%}
#products{margin:40px 0 50px}.empty{grid-column:1/-1;padding:40px;background:var(--surface);border:1px solid var(--line);border-radius:14px;color:var(--muted);text-align:center}
.notice{border:1px solid var(--line);padding:12px 16px;border-radius:10px;background:var(--surface);margin-top:15px}
footer{text-align:center;color:var(--muted);border-top:1px solid var(--line);padding:24px 0 80px;font-size:14px}
dialog{width:min(490px,96vw);max-height:90vh;overflow:auto;background:var(--surface);color:var(--text);border:1px solid var(--line);padding:24px;border-radius:20px;box-shadow:0 20px 60px #0004}
dialog::backdrop{background:#121829a8}.dialog-head{display:flex;align-items:center;justify-content:space-between}.dialog-head h2{margin:0}
.item{display:flex;align-items:center;gap:12px;border-bottom:1px solid var(--line);padding:16px 0}.item img{width:65px;height:65px;object-fit:cover;border-radius:9px}
.item-details{flex:1}.quantity{display:flex;align-items:center;gap:8px;margin-top:6px}.quantity button{background:var(--bg);color:var(--text);border:1px solid var(--line);border-radius:8px;padding:4px 12px}.remove{background:none;border:0;color:var(--accent);padding:3px;font-size:13px}
.total{display:flex;justify-content:space-between;align-items:center;margin:20px 0;font-size:21px;font-weight:800}.checkout{width:100%}
.bottom{display:none}.demo{font-size:13px;color:var(--muted)}
@media(max-width:850px){.catalog{grid-template-columns:repeat(2,1fr)}}
@media(max-width:580px){.wrap{width:92%}.hero{grid-template-columns:1fr}.hero-copy{padding:27px}.hero img{height:200px;min-height:0}.nav{height:64px}.photo{height:155px}.info{padding:12px}.price{font-size:20px}.catalog{gap:10px}.filters select{flex:1}.filters input{flex-basis:100%}.filters .btn{width:100%}.bottom{position:fixed;bottom:0;left:0;right:0;display:flex;justify-content:space-around;background:var(--surface);padding:12px;border-top:1px solid var(--line);z-index:4}.bottom a,.bottom button{font-size:13px;text-align:center;display:flex;flex-direction:column;align-items:center;background:none;border:0;color:var(--text)}}
@media(max-width:340px){.catalog{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
</style></head>
<body>
<header><div class="wrap nav"><a class="brand" href="/">pocket<span>.</span></a><div class="nav-right"><button class="icon" id="theme" aria-label="Toggle dark mode">☾</button><button class="btn ghost" data-cart>Bag ({{count}})</button></div></div></header>
<main class="wrap" id="home">
{% for message in get_flashed_messages() %}<div class="notice" role="status">{{message}}</div>{% endfor %}
<section class="hero"><div class="hero-copy"><small>SMARTPHONE COLLECTION</small><h1>Find your<br>next favourite.</h1><p>Discover a phone that fits your everyday life and your budget.</p><a class="btn" href="#products">Shop phones</a></div><img src="https://images.unsplash.com/photo-1737717926654-d4f711af597f?auto=format&fit=crop&w=1200&q=85" alt="Colourful smartphones displayed on a table"></section>
<section id="products"><h2>Explore phones</h2><p class="intro">Browse, filter and add your picks to the bag.</p>
<form class="filters" action="/#products"><input name="q" value="{{q}}" placeholder="Search phones or storage..." aria-label="Search phones"><select name="category" aria-label="Category">{% for c in ['All','Everyday','Flagship'] %}<option value="{{c}}" {% if c == category %}selected{% endif %}>{{c}}</option>{% endfor %}</select><select name="sort" aria-label="Sort products"><option value="featured">Featured</option><option value="low" {% if sort=='low' %}selected{% endif %}>Price: low to high</option><option value="high" {% if sort=='high' %}selected{% endif %}>Price: high to low</option></select><button class="btn">Apply</button></form>
<div class="catalog">
{% for p in products %}
<article class="card"><div class="photo"><img src="{{p.image}}" alt="Illustrative smartphone photograph" loading="lazy"></div><div class="info"><span class="category">{{p.category}}</span><h3>{{p.name}}</h3><p class="spec">{{p.storage}} · {{p.display}}<br>{{p.color}}</p><div class="price">{{p.price|rupees}}</div><form action="{{url_for('cart_action',product_id=p.id,action='add')}}" method="post"><input type="hidden" name="csrf" value="{{csrf}}"><input type="hidden" name="category" value="{{category}}"><input type="hidden" name="q" value="{{q}}"><input type="hidden" name="sort" value="{{sort}}"><button class="btn">Add to bag</button></form></div></article>
{% else %}<div class="empty">No phones match your search. <a href="/#products">Clear filters.</a></div>{% endfor %}
</div></section>
</main><footer>Pocket · Fictional smartphone store demo.<br>Product names, prices and photos are illustrative.</footer>
<nav class="bottom" aria-label="Mobile navigation"><a href="#home"><span>⌂</span>Home</a><a href="#products"><span>▦</span>Explore</a><button data-cart><span>▣</span>Bag ({{count}})</button></nav>
<dialog id="bag"><div class="dialog-head"><h2>Your bag</h2><button class="icon" id="close" aria-label="Close bag">×</button></div>
{% if items %}{% for p, qty in items %}<div class="item"><img src="{{p.image}}" alt=""><div class="item-details"><strong>{{p.name}}</strong><div>{{(p.price*qty)|rupees}}</div><div class="quantity">{% for action, label in [('minus','−'),('add','+') ] %}<form action="{{url_for('cart_action', product_id=p.id,action=action)}}" method="post"><input type="hidden" name="csrf" value="{{csrf}}"><input type="hidden" name="from_cart" value="1"><button aria-label="{{action}} quantity">{{label}}</button></form>{% if action=='minus' %}<span>{{qty}}</span>{% endif %}{% endfor %}<form action="{{url_for('cart_action',product_id=p.id,action='remove')}}" method="post"><input type="hidden" name="csrf" value="{{csrf}}"><input type="hidden" name="from_cart" value="1"><button class="remove">Remove</button></form></div></div></div>{% endfor %}
<div class="total"><span>Total</span><span>{{total|rupees}}</span></div><form action="{{url_for('checkout')}}" method="post"><input type="hidden" name="csrf" value="{{csrf}}"><button class="btn checkout">Place demo order</button></form><p class="demo">No actual payment, delivery or order processing.</p>
{% else %}<p>Your bag is empty. Start exploring your next phone.</p>{% endif %}</dialog>
<script>
const bag = document.getElementById('bag');
document.querySelectorAll('[data-cart]').forEach(b => b.onclick = () => bag.showModal());
document.getElementById('close').onclick = () => bag.close();
{% if show_cart %}bag.showModal();{% endif %}
const theme = document.getElementById('theme');
function setTheme(dark) {document.body.classList.toggle('dark', dark);theme.textContent=dark?'☀':'☾';try{localStorage.setItem('pocket-dark',dark?'1':'0')}catch{}}
try{setTheme(localStorage.getItem('pocket-dark')==='1')}catch{}
theme.onclick=()=>setTheme(!document.body.classList.contains('dark'));
</script></body></html>
"""

if __name__ == "__main__":
    # Development server for local Docker practice.
    app.run(host="0.0.0.0", port=5000)
