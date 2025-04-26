import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os

# Page Configuration
st.set_page_config(
    page_title="Concrete Strength Forecaster",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        margin-top: 2rem;
        background-color: #FF4B4B;
        color: white;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Constants
INPUT_RANGES = {
    'Cement': (102.0, 540.0, 278.6),
    'Blast Furnace Slag': (0.0, 359.4, 72.0),
    'Fly Ash': (0.0, 200.1, 55.5),
    'Water': (121.8, 247.0, 182.1),
    'Superplasticizer': (0.0, 32.2, 6.0),
    'Coarse Aggregate': (801.0, 1145.0, 974.4),
    'Fine Aggregate': (594.0, 992.6, 772.7),
    'Age': (1, 365, 28)
}

FEATURE_ORDER = [
    'Cement', 'Blast Furnace Slag', 'Fly Ash', 'Water', 
    'Superplasticizer', 'Coarse Aggregate', 'Fine Aggregate', 'Age'
]

@st.cache_resource
def load_model():
    model_path = os.path.join('models', 'concrete_model.pkl')
    try:
        with open(model_path, 'rb') as f:
            model = pickle.load(f)
        return model
    except FileNotFoundError:
        return None

def main():
    # Header
    st.title("🏗️ Concrete Strength Forecaster")
    st.markdown("### Instantly predict 28-day concrete compressive strength")
    st.markdown("---")

    # Layout
    col1, col2 = st.columns([1, 2])

    with col1:
        st.subheader("🧪 Mixture Ingredients")
        
        input_data = {}
        
        # Create sliders for each input
        for feature, (min_val, max_val, default) in INPUT_RANGES.items():
            if feature == 'Age':
                step = 1
                format_str = "%d days"
                min_v = int(min_val)
                max_v = int(max_val)
                val_v = int(default)
            else:
                step = 0.1
                format_str = "%.1f kg/m³"
                min_v = float(min_val)
                max_v = float(max_val)
                val_v = float(default)
                
            input_data[feature] = st.slider(
                label=feature,
                min_value=min_v,
                max_value=max_v,
                value=val_v,
                step=step,
                format=format_str
            )

    with col2:
        st.subheader("📊 Mixture Analysis")
        
        # Visualize Composition
        composition_data = {k: v for k, v in input_data.items() if k != 'Age'}
        df_comp = pd.DataFrame([composition_data])
        
        # Don't show chart if total mass is 0 (edge case)
        if df_comp.values.sum() > 0:
            st.bar_chart(df_comp.T)
        
        # Prediction Logic
        model = load_model()
        
        if st.button("Predict Strength"):
            if model:
                # Prepare input dataframe with correct column order
                df_input = pd.DataFrame([input_data])
                df_input = df_input[FEATURE_ORDER]
                
                # Predict
                prediction = model.predict(df_input)[0]
                
                # Display Result
                st.markdown("### Predicted Compressive Strength")
                st.markdown(f"""
                <div class="metric-card">
                    <h1 style="font-size: 3.5rem; color: #000;">{prediction:.2f} MPa</h1>
                </div>
                """, unsafe_allow_html=True)
                
                # Context
                st.info(f"Target Age: {input_data['Age']} days | Total Mass: {sum(composition_data.values()):.1f} kg/m³")
                
            else:
                st.error("⚠️ Model file not found. Please run the training notebook first!")

        # Water/Cement Ratio
        wc_ratio = input_data['Water'] / (input_data['Cement'] + 0.001)
        st.metric("Water/Cement Ratio", f"{wc_ratio:.2f}", delta=None, help="Lower is generally stronger")

if __name__ == "__main__":
    main()
