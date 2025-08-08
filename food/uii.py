import streamlit as st
import pymongo
import requests

# MongoDB connection
client = pymongo.MongoClient("mongodb://localhost:27017")
db = client["Food_prediction"]
collection = db["prediction"]

st.title("🍽 Food Predictor 🥗")

# Sidebar navigation
select = st.sidebar.selectbox("📑 Page Navigator", ["Registration Page", "Login Page", "Admin Page"])

# ------------------------ Registration Page ------------------------
if select == "Registration Page":
    st.header("📝 New User Registration")

    un = st.text_input("👤 Username:")
    pw = st.text_input("🔒 Password:", type="password")

    if st.button("Register"):
        if un != "" and pw != "":
            existing_user = collection.find_one({"Username": un})
            if existing_user:
                st.warning("⚠ Username already exists. Please choose another one.")
            else:
                collection.insert_one({"Username": un, "Password": pw})
                st.success("✅ New user registered successfully!")
        else:
            st.error("❌ Please enter both username and password.")

# ------------------------ Login + Prediction Page ------------------------
elif select == "Login Page":
    st.header("🔐 Login")

    un = st.text_input("👤 Username:")
    pw = st.text_input("🔒 Password:", type="password")

    if un != "" and pw != "":
        user = collection.find_one({"Username": un, "Password": pw})
        if user:
            st.markdown("---")
            st.header(f"Hi {un}, predict your food preference 🍛")

            mood = st.selectbox("😊 Your Mood:", ["happy", "sad", "neutral", "bored", "energetic", "stressed", "angry", "exicted", "tired"])
            time_of_day = st.selectbox("🕒 Time of Day:", ["breakfast", "dinner", "lunch", "evening"])
            diet = st.selectbox("🥗 Diet Preference:", ["veg", "non-veg", "vegan"])
            is_hungry = st.checkbox("Are you hungry?")
            prefers_spicy = st.checkbox("Do you prefer spicy food?")

            # Convert bool to int
            is_hungry = int(is_hungry)
            prefers_spicy = int(prefers_spicy)

            if st.button("Predict the food"):
                data = {
                    "mood": mood,
                    "time_of_day": time_of_day,
                    "is_hungry": is_hungry,
                    "prefers_spicy": prefers_spicy,
                    "diet": diet
                }

                try:
                    res = requests.post("http://127.0.0.1:8000/predict", json=data)
                    result = res.json()
                    st.success(f"🍲 Predicted Food: {result['Predicted_food']}")
                except Exception as e:
                    st.error(f"❌ Error during prediction: {e}")
        else:
            st.error("❌ Invalid username or password.")

# ------------------------ Admin Page ------------------------
elif select == "Admin Page":
    st.header("👩‍💼 Admin Login")
    admin_user = st.text_input("🔐 Admin Username")
    admin_pass = st.text_input("🔒 Admin Password", type="password")

    if st.button("Login as Admin"):
        if admin_user == "tamanna" and admin_pass == "admin123":
            st.success("✅ Welcome Admin!")
            st.markdown("### 👥 All Registered Users")

            users = list(collection.find({}, {"_id": 0}))  # hide MongoDB's _id field
            if users:
                for user in users:
                    st.write(user)
            else:
                st.info("No users found.")
        else:
            st.error("❌ Invalid admin credentials")