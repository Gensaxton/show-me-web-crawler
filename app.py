from flask import Flask, request, render_template, redirect, url_for
import stripe
import os

app = Flask(__name__)
stripe.api_key = os.getenv("STRIPE_SECRET_KEY")
PUBLIC_KEY = os.getenv("STRIPE_PUBLIC_KEY")
PRICE_ID = os.getenv("STRIPE_PRICE_ID")

@app.route("/")
def home():
    return render_template("index.html", public_key=PUBLIC_KEY)

@app.route("/create-checkout-session", methods=["POST"])
def create_checkout_session():
    session = stripe.checkout.Session.create(
        payment_method_types=["card"],
        line_items=[{
            "price": PRICE_ID,
            "quantity": 1,
        }],
        mode="subscription",
        success_url=url_for("success", _external=True),
        cancel_url=url_for("cancel", _external=True),
    )
    return redirect(session.url, code=303)

@app.route("/success")
def success():
    return "<h1>Subscription successful!</h1>"

@app.route("/cancel")
def cancel():
    return "<h1>Subscription canceled.</h1>"

if __name__ == "__main__":
    app.run(debug=True)
