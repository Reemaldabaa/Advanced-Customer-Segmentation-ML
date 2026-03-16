
# Advanced Customer Segmentation using Machine Learning

## Overview
This project applies Machine Learning techniques to segment customers based on their behavior and purchasing patterns.
Customer segmentation helps businesses understand their audience and design targeted marketing strategies.

## Problem Statement
Businesses often struggle to identify different customer groups within their data.
Using clustering algorithms, we can group customers with similar behaviors and spending habits.

## Dataset
Marketing Campaign Dataset containing information such as:
- Income
- Birth year
- Product spending
- Purchase frequency

## Project Pipeline
1. Data Exploration (EDA)
2. Data Cleaning
3. Feature Engineering
4. Feature Scaling
5. Clustering using KMeans
6. Model Evaluation using Silhouette Score
7. Visualization using PCA
8. Comparison with DBSCAN
9. Business Insights

## Feature Engineering
New features created:
- Customer Age
- Total Spending
- Total Purchases

## Models Used
- KMeans Clustering
- DBSCAN Clustering

## Evaluation Metric
- Silhouette Score

## Business Insights Example
Cluster 0 → High income & high spending → VIP Customers  
Cluster 1 → Low income but frequent purchases → Discount Seekers  
Cluster 2 → Moderate income & low engagement → Growth Opportunity  
Cluster 3 → High income but low purchases → Upsell Opportunity  

## Technologies Used
- Python
- Pandas
- Scikit-learn
- Matplotlib
- PCA

## How to Run
1. Install requirements
```
pip install -r requirements.txt
```

2. Run the notebook
```
jupyter notebook advanced_customer_segmentation_project.ipynb
```

## Future Improvements
- Add interactive dashboard with Streamlit
- Deploy model as API
- Add automated ML pipeline
