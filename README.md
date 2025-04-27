# 🏗️ Concrete Strength Forecaster

## The Problem
Testing concrete strength takes **28 days**. Engineers mix ingredients, pour cylinders, wait a month, and then crush them. If the mix fails, the project delays are massive.

## The Solution
This AI-powered tool predicts compressive strength **instantly**. By analyzing the chemical composition (Cement, Slag, Ash, Water, etc.), the XGBoost model forecasts the final MPa strength with high accuracy, saving time and resources.

## Key Features
- **Real-time Prediction:** Instant results via Streamlit UI.
- **Accurate Modeling:** Optimized XGBoost Regressor (R² > 0.9).
- **Interactive Analysis:** Visualize mix composition and strength correlation.

## Tech Stack
- **Frontend:** Streamlit
- **Modeling:** XGBoost, Scikit-Learn
- **Data:** Pandas, NumPy
- **Viz:** Matplotlib, Seaborn

## Quick Start
1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Train the model:**
   Run the `concrete_strength_analysis.ipynb` notebook to generate the model artifact.
3. **Run the app:**
   ```bash
   streamlit run app.py
   ```
