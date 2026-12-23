import csv
from config import CATEGORIES, PRICE_MULTIPLIER

# Ye bot ka dimagh hai - Temu se uthaye ga, price x3 karega, eBay ke liye tayar karega

def make_ebay_title(temu_title):
    # Temu ka naam hatana hai, taake customer ko pata na chale
    title = temu_title.replace("Temu", "").replace("TEMU", "")
    return title.strip() + " - Free Fast Shipping"

def make_ebay_price(temu_price):
    # Tumhara formula - x3
    ebay_price = float(temu_price) * PRICE_MULTIPLIER
    return round(ebay_price, 2)

def make_description(category, title):
    return f"""
{title}

Category: {category}
High Quality Product
Free Fast Shipping From USA Warehouse
30 Days Return Available
Buy With Confidence - Top Rated Seller
"""

# TEST KE LIYE - Abhi hum dummy price se check kar rahe hain
# Jab eBay ka token lagayenge to yehi code eBay pe list karega
if __name__ == "__main__":
    print("Bot Start Ho Gaya...")
    for category, keywords in CATEGORIES.items():
        for keyword in keywords:
            # Yahan bot Temu pe search karega (Agla Step me)
            # Abhi hum test ke liye ek example bana rahe hain
            temu_price = 3.00
            ebay_price = make_ebay_price(temu_price)
            ebay_title = make_ebay_title(keyword.title())
            print(f"{category} | {ebay_title} | Temu ${temu_price} -> eBay ${ebay_price}")
    print("Bot Tayyar Hai - Ab eBay se connect karna hai")
