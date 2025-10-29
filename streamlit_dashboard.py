"""
NexGen Logistics - Predictive Delivery Optimizer Dashboard

Interactive Streamlit dashboard for delivery delay prediction and optimization.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pickle
import os
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

from delivery_optimizer import DeliveryOptimizer

# Page configuration
st.set_page_config(
    page_title="NexGen Logistics - Delivery Optimizer",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .prediction-card {
        background-color: #e8f4fd;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border: 2px solid #1f77b4;
        margin: 1rem 0;
    }
    .recommendation-card {
        background-color: #fff3cd;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #ffc107;
        margin: 0.5rem 0;
    }
    .success-card {
        background-color: #d4edda;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #28a745;
        margin: 0.5rem 0;
    }
    .warning-card {
        background-color: #f8d7da;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #dc3545;
        margin: 0.5rem 0;
    }
    /* Sidebar width set to 30% by default */
    [data-testid="stSidebar"] {
        width: 30% !important;
        min-width: 30% !important;
    }
    [data-testid="stSidebar"] > div {
        width: 100% !important;
    }
    /* Fallback on narrower viewports */
    @media (max-width: 1200px) {
        [data-testid="stSidebar"] {
            width: 320px !important;
            min-width: 320px !important;
        }
    }
</style>
""", unsafe_allow_html=True)

def format_inr(value: float) -> str:
    try:
        return f"₹{value:,.0f}"
    except Exception:
        return "₹0"

def format_pct(value: float) -> str:
    try:
        return f"{value:.1%}"
    except Exception:
        return "0.0%"

@st.cache_resource
def load_data():
    """Load and cache the data."""
    data_path = "/home/aashish/Desktop/ofi ai/Case study internship data"
    optimizer = DeliveryOptimizer(data_path)
    optimizer.load_data()
    optimizer.explore_data()
    optimizer.identify_delay_drivers()
    optimizer.engineer_features()
    optimizer.train_model()
    return optimizer

@st.cache_data
def get_summary_stats(_df: pd.DataFrame):
    """Get summary statistics for the dashboard (works on filtered dataframes)."""
    combined_data = _df
    
    total_orders = len(combined_data)
    delayed_orders = combined_data['Is_Delayed'].sum()
    delay_rate = delayed_orders / total_orders
    
    avg_delay_days = combined_data[combined_data['Is_Delayed']]['Delay_Days'].mean()
    avg_customer_rating = combined_data['Customer_Rating'].mean()
    
    return {
        'total_orders': total_orders,
        'delayed_orders': delayed_orders,
        'delay_rate': delay_rate,
        'avg_delay_days': avg_delay_days,
        'avg_customer_rating': avg_customer_rating
    }

def create_delay_analysis_chart(df: pd.DataFrame):
    """Create delay analysis visualization for a given dataframe."""
    combined_data = df
    
    # Create subplots
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Delay Rate by Customer Segment', 'Delay Rate by Priority',
                       'Distance vs Delay Days', 'Carrier Performance'),
        specs=[[{"type": "bar"}, {"type": "bar"}],
               [{"type": "scatter"}, {"type": "bar"}]]
    )
    
    # Delay rate by customer segment
    delay_by_segment = combined_data.groupby('Customer_Segment')['Is_Delayed'].mean()
    fig.add_trace(
        go.Bar(x=delay_by_segment.index, y=delay_by_segment.values, 
               name="Customer Segment", marker_color='#1f77b4'),
        row=1, col=1
    )
    
    # Delay rate by priority
    delay_by_priority = combined_data.groupby('Priority')['Is_Delayed'].mean()
    fig.add_trace(
        go.Bar(x=delay_by_priority.index, y=delay_by_priority.values,
               name="Priority", marker_color='#ff7f0e'),
        row=1, col=2
    )
    
    # Distance vs Delay scatter
    fig.add_trace(
        go.Scatter(x=combined_data['Distance_KM'], y=combined_data['Delay_Days'],
                  mode='markers', name="Distance vs Delay",
                  marker=dict(color=combined_data['Is_Delayed'], 
                            colorscale='RdYlBu_r', showscale=True)),
        row=2, col=1
    )
    
    # Carrier performance
    delay_by_carrier = combined_data.groupby('Carrier')['Is_Delayed'].mean()
    fig.add_trace(
        go.Bar(x=delay_by_carrier.index, y=delay_by_carrier.values,
               name="Carrier", marker_color='#2ca02c'),
        row=2, col=2
    )
    
    fig.update_layout(height=600, showlegend=False, title_text="Delivery Delay Analysis")
    return fig

def create_route_analysis_chart(df: pd.DataFrame):
    """Create route analysis visualization for a given dataframe."""
    combined_data = df
    
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=('Traffic Delay Impact', 'Weather Impact on Delays'),
        specs=[[{"type": "bar"}, {"type": "bar"}]]
    )
    
    # Traffic delay impact
    traffic_bins = pd.cut(combined_data['Traffic_Delay_Minutes'], bins=5)
    delay_by_traffic = combined_data.groupby(traffic_bins)['Is_Delayed'].mean()
    fig.add_trace(
        go.Bar(x=[str(x) for x in delay_by_traffic.index], y=delay_by_traffic.values,
               name="Traffic Impact", marker_color='#d62728'),
        row=1, col=1
    )
    
    # Weather impact
    delay_by_weather = combined_data.groupby('Weather_Impact')['Is_Delayed'].mean()
    fig.add_trace(
        go.Bar(x=delay_by_weather.index, y=delay_by_weather.values,
               name="Weather Impact", marker_color='#9467bd'),
        row=1, col=2
    )
    
    fig.update_layout(height=400, showlegend=False, title_text="Route Analysis")
    return fig

def predict_delay_risk(optimizer, order_data):
    """Predict delay risk for a given order."""
    try:
        # Prepare the order data
        order_df = pd.DataFrame([order_data])
        
        # Apply the same feature engineering
        order_df['Order_Date'] = pd.to_datetime(order_df['Order_Date'])
        order_df['Order_DayOfWeek'] = order_df['Order_Date'].dt.dayofweek
        order_df['Order_Month'] = order_df['Order_Date'].dt.month
        
        # Distance category
        order_df['Distance_Category'] = pd.cut(order_df['Distance_KM'], 
                                             bins=[0, 200, 500, 1000, float('inf')], 
                                             labels=['Short', 'Medium', 'Long', 'Very_Long'])
        
        # Traffic category
        order_df['Traffic_Category'] = pd.cut(order_df['Traffic_Delay_Minutes'], 
                                            bins=[0, 10, 30, 60, float('inf')], 
                                            labels=['Low', 'Medium', 'High', 'Very_High'])
        
        # Order value category
        order_df['Order_Value_Category'] = pd.cut(order_df['Order_Value_INR'], 
                                                bins=[0, 1000, 5000, 10000, float('inf')], 
                                                labels=['Low', 'Medium', 'High', 'Very_High'])
        
        # Route complexity
        weather_impact_score = {'None': 0, 'Light_Rain': 1, 'Heavy_Rain': 2, 'Fog': 1, 'Storm': 3}
        order_df['Weather_Score'] = order_df['Weather_Impact'].map(weather_impact_score)
        order_df['Route_Complexity'] = (
            order_df['Distance_KM'] / 1000 + 
            order_df['Traffic_Delay_Minutes'] / 60 + 
            order_df['Weather_Score']
        )
        
        # Special handling impact
        handling_impact = {'None': 0, 'Fragile': 1, 'Hazmat': 2, 'Temperature_Controlled': 1}
        order_df['Handling_Score'] = order_df['Special_Handling'].map(handling_impact)
        
        # Encode categorical variables
        categorical_features = ['Customer_Segment', 'Priority', 'Product_Category', 'Special_Handling',
                              'Carrier', 'Weather_Impact', 'Distance_Category', 'Traffic_Category',
                              'Order_Value_Category']
        
        for feature in categorical_features:
            if feature in optimizer.le_dict:
                order_df[f'{feature}_encoded'] = optimizer.le_dict[feature].transform(order_df[feature].astype(str))
            else:
                order_df[f'{feature}_encoded'] = 0
        
        # Prepare features
        numeric_features = ['Order_Value_INR', 'Distance_KM', 'Traffic_Delay_Minutes', 'Toll_Charges_INR',
                          'Promised_Delivery_Days', 'Order_DayOfWeek', 'Order_Month', 'Route_Complexity',
                          'Handling_Score']
        
        feature_columns = [f'{f}_encoded' for f in categorical_features] + numeric_features
        X = order_df[feature_columns].fillna(0)
        
        # Scale features
        X_scaled = optimizer.scaler.transform(X)
        
        # Make prediction
        delay_prob = optimizer.model.predict_proba(X_scaled)[0][1]
        
        return delay_prob
        
    except Exception as e:
        st.error(f"Error in prediction: {str(e)}")
        return 0.5

def generate_recommendations(order_data):
    """Generate recommendations based on order characteristics."""
    recommendations = []
    
    # Distance-based recommendations
    if order_data['Distance_KM'] > 1000:
        recommendations.append({
            'type': 'warning',
            'message': 'Long distance delivery (>1000km) - Consider express service or alternative routes'
        })
    
    # Traffic-based recommendations
    if order_data['Traffic_Delay_Minutes'] > 30:
        recommendations.append({
            'type': 'warning',
            'message': 'High traffic expected - Suggest alternative route or time slot'
        })
    
    # Weather-based recommendations
    if order_data['Weather_Impact'] != 'None':
        recommendations.append({
            'type': 'warning',
            'message': f'Weather conditions ({order_data["Weather_Impact"]}) may cause delays - Monitor closely'
        })
    
    # Special handling recommendations
    if order_data['Special_Handling'] in ['Fragile', 'Hazmat']:
        recommendations.append({
            'type': 'info',
            'message': 'Special handling required - Ensure proper vehicle assignment and packaging'
        })
    
    # Priority-based recommendations
    if order_data['Priority'] == 'Express':
        recommendations.append({
            'type': 'success',
            'message': 'Express order - Prioritize and use fastest available route'
        })
    
    # Carrier recommendations
    if order_data['Carrier'] == 'GlobalTransit':
        recommendations.append({
            'type': 'warning',
            'message': 'GlobalTransit has higher delay rate - Consider alternative carrier'
        })
    
    return recommendations

def main():
    """Main dashboard function."""
    
    st.markdown('<h1 class="main-header">NexGen Logistics - Delivery Optimizer</h1>', unsafe_allow_html=True)
    
    with st.spinner('Loading data and training model...'):
        optimizer = load_data()
    
    base_df = optimizer.combined_data.copy()

    st.sidebar.title("Dashboard Controls")
    st.sidebar.caption("Filter the analysis to focus on specific segments, lanes, and partners.")

    if st.sidebar.button("Reset Filters"):
        st.session_state.pop("seg_keys", None)
        st.session_state.pop("pri_keys", None)
        st.session_state.pop("car_keys", None)
        st.session_state.pop("ori_keys", None)
        st.session_state.pop("des_keys", None)
        st.rerun()

    col_a, col_b = st.sidebar.columns(2)
    with col_a:
        sel_segment = st.multiselect(
            "Customer Segment",
            sorted(base_df['Customer_Segment'].unique().tolist()),
            default=sorted(base_df['Customer_Segment'].unique().tolist()),
            key="seg_keys",
            help="Limit results to specific customer segments"
        )
        sel_priority = st.multiselect(
            "Priority",
            sorted(base_df['Priority'].unique().tolist()),
            default=sorted(base_df['Priority'].unique().tolist()),
            key="pri_keys",
            help="Order priority level"
        )
        sel_carrier = st.multiselect(
            "Carrier",
            sorted(base_df['Carrier'].unique().tolist()),
            default=sorted(base_df['Carrier'].unique().tolist()),
            key="car_keys",
            help="Logistics partner handling delivery"
        )
    with col_b:
        sel_origin = st.multiselect(
            "Origin",
            sorted(base_df['Origin'].unique().tolist()),
            default=sorted(base_df['Origin'].unique().tolist()),
            key="ori_keys",
            help="Order pickup location"
        )
        sel_destination = st.multiselect(
            "Destination",
            sorted(base_df['Destination'].unique().tolist()),
            default=sorted(base_df['Destination'].unique().tolist()),
            key="des_keys",
            help="Order delivery location"
        )

    mask = (
        base_df['Customer_Segment'].isin(sel_segment) &
        base_df['Priority'].isin(sel_priority) &
        base_df['Carrier'].isin(sel_carrier) &
        base_df['Origin'].isin(sel_origin) &
        base_df['Destination'].isin(sel_destination)
    )
    filtered_df = base_df[mask].copy()

    stats = get_summary_stats(filtered_df)
    
    # Main tabs
    tab1, tab2, tab3, tab4 = st.tabs(["Overview", "Analysis", "Predictions", "Recommendations"])
    
    with tab1:
        st.header("Delivery Performance Overview")
        st.caption("Snapshot of current period. All values below reflect your active filters.")
        
        # KPI row (filtered)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(label="Total Orders", value=f"{stats['total_orders']:,}")
        
        with col2:
            st.metric(label="Delayed Orders", value=f"{stats['delayed_orders']:,}", delta=format_pct(stats['delay_rate']))
        
        with col3:
            st.metric(label="Avg Delay Days", value=f"{stats['avg_delay_days']:.1f}")
        
        with col4:
            st.metric(label="Avg Customer Rating", value=f"{stats['avg_customer_rating']:.1f}/5")

        st.info("Model is an MVP (AUC ≈ 0.39). Use recommendations as guidance alongside ops judgment.")
        
        st.subheader("Key Insights")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **Top Delay Drivers:**
            - Hazmat shipments: 71.4% delay rate
            - GlobalTransit carrier: 63.6% delay rate
            - Electronics category: 59.1% delay rate
            - Heavy rain conditions: 50% delay rate
            """)
        
        with col2:
            st.markdown("""
            **Best Performing Areas:**
            - Books category: 26.1% delay rate
            - QuickShip carrier: 25.8% delay rate
            - Fog conditions: 16.7% delay rate
            - Short distance routes: Lower delay risk
            """)
    
    with tab2:
        st.header("Detailed Analysis")
        
        st.subheader("Delivery Delay Analysis")
        delay_chart = create_delay_analysis_chart(filtered_df)
        delay_chart.update_layout(template="plotly_white", bargap=0.2, hovermode="x unified", height=600)
        st.plotly_chart(delay_chart, use_container_width=True)
        
        st.subheader("Route Analysis")
        route_chart = create_route_analysis_chart(filtered_df)
        route_chart.update_layout(template="plotly_white", bargap=0.2, hovermode="x unified", height=420)
        st.plotly_chart(route_chart, use_container_width=True)
        
        st.subheader("Model Feature Importance")
        if optimizer.feature_importance is not None:
            fig_importance = px.bar(
                optimizer.feature_importance.head(10),
                x='importance',
                y='feature',
                orientation='h',
                title="Top 10 Most Important Features for Delay Prediction"
            )
            fig_importance.update_layout(height=500, template="plotly_white")
            st.plotly_chart(fig_importance, use_container_width=True)
    
    with tab3:
        st.header("Delay Risk Prediction")
        
        st.subheader("Predict Delay Risk for New Orders")
        
        with st.form("prediction_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                customer_segment = st.selectbox("Customer Segment", ["Individual", "SMB", "Enterprise"])
                priority = st.selectbox("Priority", ["Economy", "Standard", "Express"])
                product_category = st.selectbox("Product Category", 
                    ["Electronics", "Fashion", "Books", "Food & Beverage", "Healthcare", "Home Goods", "Industrial"])
                special_handling = st.selectbox("Special Handling", ["None", "Fragile", "Hazmat", "Temperature_Controlled"])
            
            with col2:
                carrier = st.selectbox("Carrier", ["SpeedyLogistics", "ReliableExpress", "QuickShip", "GlobalTransit", "EcoDeliver"])
                weather_impact = st.selectbox("Weather Impact", ["None", "Light_Rain", "Heavy_Rain", "Fog", "Storm"])
                order_date = st.date_input("Order Date", value=datetime.now().date())
                promised_days = st.number_input("Promised Delivery Days", min_value=1, max_value=30, value=3)
            
            col3, col4 = st.columns(2)
            
            with col3:
                order_value = st.number_input("Order Value (INR)", min_value=0.0, value=1000.0)
                distance_km = st.number_input("Distance (KM)", min_value=0.0, value=500.0)
            
            with col4:
                traffic_delay = st.number_input("Traffic Delay (Minutes)", min_value=0, value=20)
                toll_charges = st.number_input("Toll Charges (INR)", min_value=0.0, value=100.0)
            
            submitted = st.form_submit_button("Predict Delay Risk")
        
        if submitted:
            # Prepare order data
            order_data = {
                'Customer_Segment': customer_segment,
                'Priority': priority,
                'Product_Category': product_category,
                'Special_Handling': special_handling,
                'Carrier': carrier,
                'Weather_Impact': weather_impact,
                'Order_Date': order_date,
                'Promised_Delivery_Days': promised_days,
                'Order_Value_INR': order_value,
                'Distance_KM': distance_km,
                'Traffic_Delay_Minutes': traffic_delay,
                'Toll_Charges_INR': toll_charges
            }
            
            delay_prob = predict_delay_risk(optimizer, order_data)
            
            st.subheader("Prediction Results")
            
            col1, col2 = st.columns(2)
            
            with col1:
                if delay_prob < 0.3:
                    st.markdown('<div class="success-card">', unsafe_allow_html=True)
                    st.success(f"LOW RISK - Delay Probability: {delay_prob:.1%}")
                    st.markdown('</div>', unsafe_allow_html=True)
                elif delay_prob < 0.6:
                    st.markdown('<div class="warning-card">', unsafe_allow_html=True)
                    st.warning(f"MEDIUM RISK - Delay Probability: {delay_prob:.1%}")
                    st.markdown('</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="warning-card">', unsafe_allow_html=True)
                    st.error(f"HIGH RISK - Delay Probability: {delay_prob:.1%}")
                    st.markdown('</div>', unsafe_allow_html=True)
            
            with col2:
                if delay_prob < 0.3:
                    st.info("This order has a low risk of delay. Standard procedures should be sufficient.")
                elif delay_prob < 0.6:
                    st.warning("This order has moderate delay risk. Consider proactive measures.")
                else:
                    st.error("This order has high delay risk. Immediate intervention recommended.")
    
    with tab4:
        st.header("Recommendations & Interventions")
        
        if 'order_data' in locals():
            st.subheader("Order-Specific Recommendations")
            
            recommendations = generate_recommendations(order_data)
            
            for rec in recommendations:
                if rec['type'] == 'success':
                    st.markdown('<div class="success-card">', unsafe_allow_html=True)
                    st.success(f"{rec['message']}")
                    st.markdown('</div>', unsafe_allow_html=True)
                elif rec['type'] == 'warning':
                    st.markdown('<div class="warning-card">', unsafe_allow_html=True)
                    st.warning(f"{rec['message']}")
                    st.markdown('</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="recommendation-card">', unsafe_allow_html=True)
                    st.info(f"{rec['message']}")
                    st.markdown('</div>', unsafe_allow_html=True)
        
        st.subheader("General Optimization Strategies")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **Vehicle & Route Optimization:**
            - Assign newer vehicles to high-priority orders
            - Use real-time traffic data for route planning
            - Implement dynamic rerouting for weather delays
            - Optimize vehicle capacity utilization
            """)
            
            st.markdown("""
            **Order Management:**
            - Prioritize express orders in scheduling
            - Group similar destinations for efficiency
            - Implement buffer time for special handling
            - Use predictive analytics for capacity planning
            """)
        
        with col2:
            st.markdown("""
            **Customer Communication:**
            - Proactive delay notifications
            - Real-time tracking updates
            - Alternative delivery options
            - Compensation for delays
            """)
            
            st.markdown("""
            **Performance Monitoring:**
            - Track carrier performance metrics
            - Monitor weather impact patterns
            - Analyze customer feedback trends
            - Regular model retraining
            """)
        
        st.subheader("Export Results")
        
        if st.button("Export Analysis Report"):
            # Create a summary report
            report_data = {
                'Analysis_Date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'Total_Orders_Analyzed': stats['total_orders'],
                'Overall_Delay_Rate': f"{stats['delay_rate']:.1%}",
                'Average_Delay_Days': f"{stats['avg_delay_days']:.1f}",
                'Average_Customer_Rating': f"{stats['avg_customer_rating']:.1f}/5",
                'Model_Performance': "Random Forest (AUC: 0.393)",
                'Top_Delay_Driver': "Hazmat shipments (71.4% delay rate)",
                'Best_Performing_Category': "Books (26.1% delay rate)"
            }
            
            report_df = pd.DataFrame(list(report_data.items()), columns=['Metric', 'Value'])
            
            # Convert to CSV
            csv = report_df.to_csv(index=False)
            
            st.download_button(
                label="Download Analysis Report (CSV)",
                data=csv,
                file_name=f"nexgen_delivery_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )



if __name__ == "__main__":
    main()
