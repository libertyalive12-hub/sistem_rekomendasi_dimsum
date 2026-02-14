from flask import Flask, render_template, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from models import db, User, ProductFeature, Product, Review 
from config import Config

app = Flask(__name__)
app.secret_key = "secret-key-admin"

# database config
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://username:password@localhost/db_dimsum"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# hubungkan db ke app
db.init_app(app)


@app.route("/")
def index():
    return "Home Page"

#
# ADMIN
#

@app.route("/login-admin")
def login_admin():
    session["role"] = "admin"
    return redirect(url_for("admin_dashboard"))

@app.route("/admin")
def admin_dashboard():
    if session.get("role") != "admin":
        return redirect(url_for("index"))

    return render_template("admin/dashboard.html")

@app.route("/admin/products")
def admin_products():
    if session.get("role") != "admin":
        return redirect(url_for("index"))

    products = Product.query.all()
    return render_template("admin/products.html", products=products)

@app.route("/admin/products/add", methods=["GET", "POST"])
def add_product():
    if session.get("role") != "admin":
        return redirect(url_for("index"))

    if request.method == "POST":
        nama = request.form["nama"]
        harga = request.form["harga"]
        stok = request.form["stok"]
        foto = request.form["foto"]

        product = Product(
            nama_produk=nama,
            harga=harga,
            stok=stok,
            foto_produk=foto
        )
        db.session.add(product)
        db.session.commit()

        return redirect(url_for("admin_products"))

    return render_template("admin/add_product.html")


@app.route("/admin/products/edit/<int:id>", methods=["GET", "POST"])
def edit_product(id):
    if session.get("role") != "admin":
        return redirect(url_for("index"))

    product = Product.query.get_or_404(id)

    if request.method == "POST":
        product.nama_produk = request.form["nama"]
        product.harga = request.form["harga"]
        product.stok = request.form["stok"]
        product.foto_produk = request.form["foto"]

        db.session.commit()
        return redirect(url_for("admin_products"))

    return render_template("admin/edit_product.html", product=product)

@app.route("/admin/products/delete/<int:id>")
def delete_product(id):
    if session.get("role") != "admin":
        return redirect(url_for("index"))

    product = Product.query.get_or_404(id)
    db.session.delete(product)
    db.session.commit()

    return redirect(url_for("admin_products"))



    #
    # USER
    #

@app.route("/login-customer")
def login_customer():
    session["role"] = "customer"
    return redirect(url_for("customer_dashboard"))


@app.route("/customer")
def customer_dashboard():
    if session.get("role") != "customer":
        return redirect(url_for("index"))

    return render_template("customer/dashboard.html")

if __name__ == "__main__":
    app.run(debug=True)
