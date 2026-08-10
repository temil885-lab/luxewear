from flask import Flask, render_template

app = Flask(__name__)

business = {
    "name": "LUXEWEAR",
    "tagline": "Premium Fashion. Made for You.",
    "whatsapp": "2348000000000",
    "location": "Kano, Nigeria"
}

products = [
    {
        "name": "Classic Black Set",
        "price": "₦35,000",
        "image": "https://images.unsplash.com/photo-1490481651871-ab68de25d43d?auto=format&fit=crop&w=900&q=80"
    },
    {
        "name": "Luxury Casual",
        "price": "₦42,000",
        "image": "https://images.unsplash.com/photo-1483985988355-763728e1935b?auto=format&fit=crop&w=900&q=80"
    },
    {
        "name": "Signature Collection",
        "price": "₦55,000",
        "image": "https://images.unsplash.com/photo-1529139574466-a303027c1d8b?auto=format&fit=crop&w=900&q=80"
    }
]


@app.route("/")
def home():
    return render_template(
        "index.html",
        business=business,
        products=products
    )


if __name__ == "__main__":
    app.run(debug=True)
