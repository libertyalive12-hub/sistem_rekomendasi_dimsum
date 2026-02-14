from db import db

class User(db.Model):
    __tablename__ = "users"

    user_id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(255))
    role = db.Column(db.Enum("admin", "customer"))

class Product(db.Model):
    __tablename__ = "products"

    product_id = db.Column(db.Integer, primary_key=True)
    nama_produk = db.Column(db.String(100))
    harga = db.Column(db.Float)
    stok = db.Column(db.Integer)
    foto_produk = db.Column(db.String(255))

class ProductFeature(db.Model):
    __tablename__ = "product_features"

    feature_id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey("products.product_id"))
    feature_name = db.Column(db.String(50))
    feature_value = db.Column(db.String(50))

class Review(db.Model):
    __tablename__ = "reviews"

    review_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"))
    product_id = db.Column(db.Integer, db.ForeignKey("products.product_id"))
    rating = db.Column(db.Integer)
