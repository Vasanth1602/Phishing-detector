import streamlit as st
import numpy as np
import pickle
from convert import convertion
from feature import FeatureExtraction

# Load the model
file = open("newmodel.pkl", "rb")
gbc = pickle.load(file)
file.close()

# Streamlit UI
def main():
    st.title("Phishing URL Prediction")

    # Input URL from user
    url = st.text_input("Enter the URL for prediction:")

    if st.button("Predict"):
        if url:
            # Extract features from the URL
            obj = FeatureExtraction(url)
            x = np.array(obj.getFeaturesList()).reshape(1, 30)
            
            # Make a prediction
            y_pred = gbc.predict(x)[0]
            result = "Safe" if y_pred == 1 else "Unsafe"

            # Conversion function (optional)
            name = convertion(url, int(y_pred))

            # Show result to the user
            st.write(f"The URL is {result}.")
            st.write(f"Additional information: {name}")
        else:
            st.error("Please enter a URL to proceed.")

if __name__ == "__main__":
    main()
