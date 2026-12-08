from predict import predict_crop

# Sample soil and weather conditions
result = predict_crop(
    N=90,
    P=42,
    K=43,
    temperature=25,
    humidity=80,
    ph=6.5,
    rainfall=200
)

print("AgriMind AI Crop Recommendation")
print("--------------------------------")
print("Recommended Crop:", result)