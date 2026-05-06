from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///shop_full.db'
db = SQLAlchemy(app)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    price = db.Column(db.Float)

class Cart(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)

class CartItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    cart_id = db.Column(db.Integer)
    product_id = db.Column(db.Integer)
    quantity = db.Column(db.Integer)

with app.app_context():
    db.create_all()

    p1 = Product(name="Phone", price=500)
    p2 = Product(name="Laptop", price=1200)

    cart = Cart(user_id=1)
    item1 = CartItem(cart_id=1, product_id=1, quantity=2)

    db.session.add_all([p1, p2, cart, item1])
    db.session.commit()
