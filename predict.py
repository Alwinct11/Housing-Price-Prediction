import os
os.chdir(r"/home/alwin/2cloud/task5")
print(os.listdir())
import pickle
import numpy as np

# Load model and scaler
model = pickle.load(open("house_price_model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

print("=== House Price Prediction Program ===")
print("Enter the following details carefully:\n")

# Take user inputs
area = float(input("Enter area of house (in sq ft, e.g., 3000): "))
bedrooms = int(input("Enter number of bedrooms (e.g., 3): "))
bathrooms = int(input("Enter number of bathrooms (e.g., 2): "))
stories = int(input("Enter number of stories (e.g., 2): "))
parking = int(input("Enter number of parking spaces (e.g., 1): "))

mainroad = int(input("Is the house on main road? (yes=1, no=0): "))
guestroom = int(input("Does it have a guest room? (yes=1, no=0): "))
basement = int(input("Does it have a basement? (yes=1, no=0): "))
hotwaterheating = int(input("Hot water heating available? (yes=1, no=0): "))
airconditioning = int(input("Air conditioning available? (yes=1, no=0): "))
prefarea = int(input("Is it in preferred area? (yes=1, no=0): "))

print("\nFurnishing status:")
print("1 = Semi-furnished")
print("2 = Unfurnished")
print("3 = Furnished")

furnishing = int(input("Enter furnishing choice (1/2/3): "))

# Encoding furnishing status (drop_first=True logic)
if furnishing == 1:        # semi-furnished
    semi_furnished = 1
    unfurnished = 0
elif furnishing == 2:      # unfurnished
    semi_furnished = 0
    unfurnished = 1
else:                      # furnished (baseline)
    semi_furnished = 0
    unfurnished = 0

# Create input array in correct order
input_data = np.array([[area, bedrooms, bathrooms, stories, parking,
                        mainroad, guestroom, basement, hotwaterheating,
                        airconditioning, prefarea, semi_furnished, unfurnished]])

# Scale input
input_scaled = scaler.transform(input_data)

# Predict
predicted_price = model.predict(input_scaled)

print("\n==============================")
print(" Predicted House Price: ₹", round(predicted_price[0], 2))
print("==============================")
