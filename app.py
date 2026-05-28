import streamlit as st
import pickle

# Load files
model = pickle.load(open("model.pkl", "rb"))
encoders = pickle.load(open("encoders.pkl", "rb"))

st.title("🚗 Smart Vehicle Price Predictor (On-Road)")

# 🔹 City selection (NEW 🔥)
city = st.selectbox("Select City", [
    "Mumbai", "Delhi", "Hyderabad", "Bangalore", "Chennai",
    "Kolkata", "Pune", "Ahmedabad", "Jaipur", "Lucknow",
    "Chandigarh", "Bhopal", "Indore", "Kochi", "Patna"
])

# 🔥 City-wise RTO tax
city_tax = {
    "Mumbai": 0.14,
    "Delhi": 0.12,
    "Hyderabad": 0.13,
    "Bangalore": 0.15,
    "Chennai": 0.11,
    "Kolkata": 0.10,
    "Pune": 0.13,
    "Ahmedabad": 0.11,
    "Jaipur": 0.10,
    "Lucknow": 0.12,
    "Chandigarh": 0.09,
    "Bhopal": 0.10,
    "Indore": 0.10,
    "Kochi": 0.12,
    "Patna": 0.11
}

# 🔹 Brand selection
brand = st.selectbox("Brand", encoders["brand"].classes_)

# 🔥 Dynamic Model Filtering
brand_model_map = {
    "Maruti": ["Swift", "Baleno", "Ertiga", "Dzire"],
    "Hyundai": ["i20", "Creta", "Venue", "Alcazar"],
    "Tata": ["Nexon", "Punch", "Safari", "Harrier"],
    "Mahindra": ["XUV300", "XUV700", "Scorpio", "Bolero"],
    "Toyota": ["Innova", "Glanza", "Fortuner", "Urban Cruiser"]
}

filtered_models = brand_model_map.get(brand, encoders["model"].classes_)
model_name = st.selectbox("Model", filtered_models)

# Other inputs
seating = st.selectbox("Seating Capacity", [5, 7])
fuel = st.selectbox("Fuel Type", encoders["fuel_type"].classes_)
color = st.selectbox("Color", encoders["color"].classes_)

# 🔹 Prediction
if st.button("Predict On-Road Price"):

    b = encoders["brand"].transform([brand])[0]
    m = encoders["model"].transform([model_name])[0]
    f = encoders["fuel_type"].transform([fuel])[0]
    c = encoders["color"].transform([color])[0]

    # 🔹 Predicted Ex-showroom price
    ex_showroom_price = model.predict([[b, m, seating, f, c]])[0]

    # 🔥 Dynamic RTO based on city
    rto_rate = city_tax.get(city, 0.12)
    rto = rto_rate * ex_showroom_price

    # Other charges
    insurance = 0.05 * ex_showroom_price
    handling = 10000
    registration = 5000

    # Final price
    onroad_price = ex_showroom_price + rto + insurance + handling + registration

    # Price range
    if onroad_price < 1000000:
        range_label = "Low Budget"
    elif onroad_price < 2000000:
        range_label = "Medium Budget"
    else:
        range_label = "High Budget"

    # Display
    st.subheader(f"📍 Price Breakdown for {city}")
    st.write(f"Ex-Showroom Price: ₹ {round(ex_showroom_price, 2)}")
    st.write(f"RTO ({int(rto_rate*100)}%): ₹ {round(rto, 2)}")
    st.write(f"Insurance (5%): ₹ {round(insurance, 2)}")
    st.write(f"Handling Charges: ₹ {handling}")
    st.write(f"Registration Fees: ₹ {registration}")

    st.success(f"🚗 On-Road Price: ₹ {round(onroad_price, 2)}")
    st.info(f"📊 Price Range: {range_label}")