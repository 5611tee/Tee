import streamlit as st
import requests
from PIL import Image
import random
import datetime

# --- Streamlit App Setup ---
st.set_page_config(page_title="AI Flip Tee Finder", page_icon="👕")
st.title("👕 AI Flip Tee Finder")

# --- Upload T-shirt Image ---
uploaded = st.file_uploader("Upload a T-shirt photo", type=["jpg", "jpeg", "png"])

if uploaded:
    img = Image.open(uploaded)
    st.image(img, caption="Your T-shirt", use_column_width=True)

    # --- AI Detection Placeholder ---
    brands = ["Nike", "Harley", "Coca-Cola", "Band Tee", "Cartoon"]
    categories = ["Band", "Business Logo", "Sporting Event", "Pop Culture"]
    decades = ["1970s", "1980s", "1990s", "2000s", "2010s"]
    
    brand = random.choice(brands)
    category = random.choice(categories)
    decade = random.choice(decades)
    
    # --- Fetch Data from eBay ---
    ebay_api_url = f"https://api.ebay.com/buy/browse/v1/item_summary/search?q={brand}&filter=price:[10..100]"
    ebay_headers = {"Authorization": "Bearer YOUR_EBAY_API_KEY"}
    ebay_response = requests.get(ebay_api_url, headers=ebay_headers)
    ebay_data = ebay_response.json()
    
    if ebay_data.get("itemSummaries"):
        ebay_prices = [item["price"]["value"] for item in ebay_data["itemSummaries"]]
        ebay_avg_price = sum(ebay_prices) / len(ebay_prices)
        ebay_trend = "Up" if ebay_avg_price > 50 else "Stable"
    else:
        ebay_avg_price = 0
        ebay_trend = "No data"
    
    # --- Fetch Data from Etsy ---
    etsy_api_url = f"https://openapi.etsy.com/v2/listings/active.js?api_key=YOUR_ETSY_API_KEY&keywords={brand}"
    etsy_response = requests.get(etsy_api_url)
    etsy_data = etsy_response.json()
    
    if etsy_data.get("results"):
        etsy_prices = [item["price"] for item in etsy_data["results"]]
        etsy_avg_price = sum(etsy_prices) / len(etsy_prices)
        etsy_trend = "Up" if etsy_avg_price > 50 else "Stable"
    else:
        etsy_avg_price = 0
        etsy_trend = "No data"
    
    # --- Display Results ---
    st.subheader("Detected Info")
    st.write(f"**Brand/Logo:** {brand}")
    st.write(f"**Category:** {category}")
    st.write(f"**Estimated Era:** {decade}")
    
    st.subheader("Resale Data")
    st.write(f"**eBay Average Price:** ${ebay_avg_price:.2f}")
    st.write(f"**eBay Trend:** {ebay_trend}")
    st.write(f"**Etsy Average Price:** ${etsy_avg_price:.2f}")
    st.write(f"**Etsy Trend:** {etsy_trend}")
    
    st.subheader("Listing Tips")
    st.write("""
    - Take clear photos of front, back, and tag  
    - Note size & condition  
    - Add keywords based on detected category:  
      *Band*: band name, vintage tour, concert tee  
      *Business Logo*: brand name, logo, vintage  
      *Sporting Event*: year, event name, team  
      *Pop Culture*: cartoon, movie, collab  
    """)
