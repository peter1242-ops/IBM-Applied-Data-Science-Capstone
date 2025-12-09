# 🛰 Applied Data Science Capstone – SpaceX Falcon 9 Landing Prediction

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/d/de/SpaceX_Falcon_9_Flight_20_%28cropped%29.jpg/640px-SpaceX_Falcon_9_Flight_20_%28cropped%29.jpg" width="650">
</p>

---

## 📌 Project Overview

This capstone project focuses on analyzing SpaceX Falcon 9 launch records to understand what factors influence whether the **first stage booster successfully lands**.  

SpaceX's ability to reuse Falcon 9 boosters drastically reduces launch costs—from ~$165M to ~$62M per launch.  
Predicting successful landing outcomes provides insights for business strategy, aerospace competition, and mission cost estimates.

---

## 🎯 Objectives

- Understand launch patterns across various SpaceX sites  
- Explore the relationship between payload mass, booster type, and success rate  
- Build interactive visual analytics using Folium & Plotly Dash  
- Apply machine learning classification models to predict booster landing outcome  

---

## 🧠 Methodology / Project Stages

| Stage | Description |
|-------|------------|
| **1️⃣ Data Collection** | REST API extraction + web scraping from Wikipedia |
| **2️⃣ Data Wrangling** | Cleaning missing values, feature engineering (`class` variable) |
| **3️⃣ Exploratory Data Analysis (EDA)** | SQL queries, visual exploration, statistical patterns |
| **4️⃣ Interactive Visual Analytics** | Folium geospatial maps + Plotly Dash interactive dashboard |
| **5️⃣ Predictive Modeling** | Classification models using Scikit-Learn, hyperparameter tuning |

---

## 📍 Key Features Built

✔️ **Folium Map:** Visualizes launch locations, proximities to coastlines, rail, cities  
✔️ **Plotly Dashboard:** Interactive graphs to explore relationships  
✔️ **SQL Insights:** Trends extracted using SQL analytical queries  
✔️ **ML Modeling:** Logistic Regression, Decision Trees, SVM, Random Forest, and GridSearchCV  

---

## 📊 Interactive Dashboard Preview

The dashboard allows users to:

- Select launch sites
- Filter by payload range
- View success patterns by booster version

> Features include:
- 🎯 Success Pie Chart
- 📈 Payload vs Outcome Scatter Plot
- 🎨 Dynamic updates based on user selections

---

## 🔍 Machine Learning Results

| Model | Accuracy After Optimization |
|-------|-----------------------------|
| Logistic Regression | ⭐⭐ |
| Decision Tree | ⭐⭐⭐⭐ |
| Support Vector Machine | ⭐⭐⭐ |
| Random Forest + GridSearchCV | 🏆 **Best Performance** |

The **Random Forest model** delivered the strongest predictive performance due to its ability to handle non-linear relationships and mixed feature types.

---

## 🧰 Skills & Tools Used

| Category | Technologies |
|----------|-------------|
| **Languages** | Python, SQL |
| **Libraries** | `pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`, `plotly`, `folium` |
| **Machine Learning** | Logistic Regression, SVM, Decision Trees, Random Forest, GridSearchCV |
| **Dashboarding** | Plotly Dash |
| **Data Collection** | REST API, Web Scraping (`BeautifulSoup`) |

---

## 📂 Repository Structure

