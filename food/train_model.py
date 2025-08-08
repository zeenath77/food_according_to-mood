import pandas as pd
from pymongo import MongoClient
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import joblib

# ✅ Connect to correct MongoDB
client = MongoClient("mongodb://localhost:27017")
db = client["data_sets"]                 # ← correct DB name
collection = db["datasets"]             # ← correct collection name

# ✅ Load data from MongoDB
data = list(collection.find({}, {"_id": 0}))
df = pd.DataFrame(data)

# ✅ Debug: Show column names
print("📄 Available columns in DataFrame:", df.columns.tolist())


# ✅ Label encode categorical columns
label_encoders = {}
for col in ["mood", "time_of_day", "diet", "food_prediction"]:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = le

# ✅ Define features and target
X = df.drop(columns=["food_prediction"])
y = df["food_prediction"]

# ✅ Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ✅ Train model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# ✅ Save model and encoders
joblib.dump(model, "food_model.pkl")
joblib.dump(label_encoders, "label_encoders.pkl")

# ✅ Show accuracy
accuracy = model.score(X_test, y_test)
print(f"✅ Model trained successfully! Accuracy: {accuracy:.2f}")




