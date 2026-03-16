
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

st.title("Customer Segmentation Dashboard")

income = st.slider("Income", 0, 200000, 50000)
age = st.slider("Customer Age", 18, 80, 30)
spending = st.slider("Total Spending", 0, 3000, 500)
purchases = st.slider("Total Purchases", 0, 50, 10)

data = pd.DataFrame([[age, income, spending, purchases]],
                    columns=["Customer_Age","Income","Total_Spending","Total_Purchases"])

scaler = StandardScaler()
scaled = scaler.fit_transform(data)

model = KMeans(n_clusters=4, random_state=42)
model.fit(scaled)

cluster = model.predict(scaled)

st.write("Predicted Customer Segment:", int(cluster[0]))
