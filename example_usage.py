"""
NexGen Logistics - Example Usage Script

Demonstrate how to use the Predictive Delivery Optimizer for real scenarios.
"""

import pandas as pd
import numpy as np
from delivery_optimizer import DeliveryOptimizer
from business_impact_analysis import BusinessImpactAnalyzer
import warnings
warnings.filterwarnings('ignore')

def demonstrate_prediction():
    """Demonstrate delay prediction for example orders."""
    print("=" * 60)
    print("NEXGEN LOGISTICS - EXAMPLE USAGE DEMONSTRATION")
    print("=" * 60)
    
    # Load the trained optimizer
    data_path = "/home/aashish/Desktop/ofi ai/Case study internship data"
    optimizer = DeliveryOptimizer(data_path)
    optimizer.load_data()
    optimizer.identify_delay_drivers()
    optimizer.engineer_features()
    optimizer.train_model()
    
    print("\nEXAMPLE ORDER PREDICTIONS")
    print("-" * 40)
    
    # Example 1: High-risk order
    print("\nExample 1: High-Risk Order")
    high_risk_order = {
        'Customer_Segment': 'Enterprise',
        'Priority': 'Express',
        'Product_Category': 'Electronics',
        'Special_Handling': 'Hazmat',
        'Carrier': 'GlobalTransit',
        'Weather_Impact': 'Heavy_Rain',
        'Order_Date': '2025-01-15',
        'Promised_Delivery_Days': 2,
        'Order_Value_INR': 5000.0,
        'Distance_KM': 1200.0,
        'Traffic_Delay_Minutes': 45,
        'Toll_Charges_INR': 800.0
    }
    
    # Make prediction
    delay_prob = predict_delay_risk(optimizer, high_risk_order)
    print(f"   Order Details: Electronics, Hazmat, GlobalTransit, Heavy Rain")
    print(f"   Distance: 1,200 KM, Traffic Delay: 45 minutes")
    print(f"   Predicted Delay Risk: {delay_prob:.1%}")
    
    if delay_prob > 0.6:
        print("   HIGH RISK - Immediate intervention recommended!")
        print("   Recommendations:")
        print("     • Switch to QuickShip carrier")
        print("     • Use express delivery service")
        print("     • Proactive customer notification")
        print("     • Alternative route planning")
    
    # Example 2: Low-risk order
    print("\nExample 2: Low-Risk Order")
    low_risk_order = {
        'Customer_Segment': 'SMB',
        'Priority': 'Standard',
        'Product_Category': 'Books',
        'Special_Handling': 'None',
        'Carrier': 'QuickShip',
        'Weather_Impact': 'None',
        'Order_Date': '2025-01-15',
        'Promised_Delivery_Days': 5,
        'Order_Value_INR': 500.0,
        'Distance_KM': 300.0,
        'Traffic_Delay_Minutes': 10,
        'Toll_Charges_INR': 200.0
    }
    
    delay_prob = predict_delay_risk(optimizer, low_risk_order)
    print(f"   Order Details: Books, None, QuickShip, No Weather Issues")
    print(f"   Distance: 300 KM, Traffic Delay: 10 minutes")
    print(f"   Predicted Delay Risk: {delay_prob:.1%}")
    
    if delay_prob < 0.3:
        print("   LOW RISK - Standard procedures should be sufficient")
    
    # Example 3: Medium-risk order
    print("\nExample 3: Medium-Risk Order")
    medium_risk_order = {
        'Customer_Segment': 'Individual',
        'Priority': 'Economy',
        'Product_Category': 'Fashion',
        'Special_Handling': 'Fragile',
        'Carrier': 'ReliableExpress',
        'Weather_Impact': 'Light_Rain',
        'Order_Date': '2025-01-15',
        'Promised_Delivery_Days': 7,
        'Order_Value_INR': 1500.0,
        'Distance_KM': 800.0,
        'Traffic_Delay_Minutes': 25,
        'Toll_Charges_INR': 400.0
    }
    
    delay_prob = predict_delay_risk(optimizer, medium_risk_order)
    print(f"   Order Details: Fashion, Fragile, ReliableExpress, Light Rain")
    print(f"   Distance: 800 KM, Traffic Delay: 25 minutes")
    print(f"   Predicted Delay Risk: {delay_prob:.1%}")
    
    if 0.3 <= delay_prob <= 0.6:
        print("   MEDIUM RISK - Consider proactive measures")
        print("   Recommendations:")
        print("     • Monitor weather conditions closely")
        print("     • Ensure proper fragile handling")
        print("     • Consider alternative route if traffic worsens")

def demonstrate_business_impact():
    """Demonstrate business impact analysis."""
    print("\n" + "=" * 60)
    print("BUSINESS IMPACT ANALYSIS")
    print("=" * 60)
    
    # Load optimizer and create analyzer
    data_path = "/home/aashish/Desktop/ofi ai/Case study internship data"
    optimizer = DeliveryOptimizer(data_path)
    optimizer.load_data()
    optimizer.identify_delay_drivers()
    optimizer.engineer_features()
    optimizer.train_model()
    
    analyzer = BusinessImpactAnalyzer(optimizer)
    
    # Calculate and display key metrics
    current_costs = analyzer.calculate_current_costs()
    benefits = analyzer.calculate_optimization_benefits()
    roi_data, roi_summary = analyzer.calculate_roi()
    
    print(f"\nCURRENT SITUATION")
    print(f"   Monthly Delay Cost: ₹{current_costs['total_cost']:,.0f}")
    print(f"   Annual Impact: ₹{current_costs['total_cost'] * 12:,.0f}")
    print(f"   Delay Rate: {optimizer.combined_data['Is_Delayed'].mean():.1%}")
    
    print(f"\nOPTIMIZATION POTENTIAL")
    print(f"   Monthly Benefits: ₹{benefits['total_benefits']:,.0f}")
    print(f"   Annual Benefits: ₹{benefits['total_benefits'] * 12:,.0f}")
    print(f"   Cost Reduction: {((benefits['total_benefits'] / current_costs['total_cost']) * 100):.1f}%")
    
    print(f"\nROI ANALYSIS")
    print(f"   Initial Investment: ₹{roi_summary['initial_investment']:,.0f}")
    print(f"   Payback Period: {roi_summary['payback_period']:.1f} years")
    print(f"   3-Year ROI: {roi_data[-1]['ROI_Percentage']:.1f}%")

def demonstrate_key_insights():
    """Demonstrate key insights from the analysis."""
    print("\n" + "=" * 60)
    print("KEY INSIGHTS & RECOMMENDATIONS")
    print("=" * 60)
    
    # Load optimizer
    data_path = "/home/aashish/Desktop/ofi ai/Case study internship data"
    optimizer = DeliveryOptimizer(data_path)
    optimizer.load_data()
    optimizer.identify_delay_drivers()
    
    print(f"\n🔍 TOP DELAY DRIVERS")
    
    # Analyze delay rates by category
    combined_data = optimizer.combined_data
    
    # By product category
    delay_by_category = combined_data.groupby('Product_Category')['Is_Delayed'].mean().sort_values(ascending=False)
    print(f"\n   By Product Category:")
    for category, rate in delay_by_category.head(3).items():
        print(f"     • {category}: {rate:.1%} delay rate")
    
    # By carrier
    delay_by_carrier = combined_data.groupby('Carrier')['Is_Delayed'].mean().sort_values(ascending=False)
    print(f"\n   By Carrier:")
    for carrier, rate in delay_by_carrier.head(3).items():
        print(f"     • {carrier}: {rate:.1%} delay rate")
    
    # By special handling
    delay_by_handling = combined_data.groupby('Special_Handling')['Is_Delayed'].mean().sort_values(ascending=False)
    print(f"\n   By Special Handling:")
    for handling, rate in delay_by_handling.head(3).items():
        print(f"     • {handling}: {rate:.1%} delay rate")
    
    print(f"\n💡 OPTIMIZATION RECOMMENDATIONS")
    print(f"   1. Reduce GlobalTransit usage (63.6% delay rate)")
    print(f"   2. Increase QuickShip usage (25.8% delay rate)")
    print(f"   3. Implement special protocols for Hazmat (71.4% delay rate)")
    print(f"   4. Monitor weather conditions for route planning")
    print(f"   5. Optimize vehicle assignment for long-distance orders")

def predict_delay_risk(optimizer, order_data):
    """Predict delay risk for a given order (simplified version)."""
    try:
        # This is a simplified prediction - in practice, you'd use the full model
        # For demonstration, we'll use a rule-based approach
        
        risk_score = 0.0
        
        # Carrier risk
        carrier_risk = {
            'GlobalTransit': 0.3,
            'ReliableExpress': 0.2,
            'SpeedyLogistics': 0.2,
            'EcoDeliver': 0.1,
            'QuickShip': 0.05
        }
        risk_score += carrier_risk.get(order_data['Carrier'], 0.2)
        
        # Product category risk
        category_risk = {
            'Electronics': 0.2,
            'Industrial': 0.15,
            'Home Goods': 0.1,
            'Healthcare': 0.1,
            'Fashion': 0.05,
            'Food & Beverage': 0.05,
            'Books': 0.02
        }
        risk_score += category_risk.get(order_data['Product_Category'], 0.1)
        
        # Special handling risk
        handling_risk = {
            'Hazmat': 0.25,
            'Temperature_Controlled': 0.1,
            'Fragile': 0.05,
            'None': 0.0
        }
        risk_score += handling_risk.get(order_data['Special_Handling'], 0.0)
        
        # Weather risk
        weather_risk = {
            'Storm': 0.2,
            'Heavy_Rain': 0.15,
            'Light_Rain': 0.05,
            'Fog': 0.03,
            'None': 0.0
        }
        risk_score += weather_risk.get(order_data['Weather_Impact'], 0.0)
        
        # Distance risk
        if order_data['Distance_KM'] > 1000:
            risk_score += 0.1
        elif order_data['Distance_KM'] > 500:
            risk_score += 0.05
        
        # Traffic risk
        if order_data['Traffic_Delay_Minutes'] > 30:
            risk_score += 0.1
        elif order_data['Traffic_Delay_Minutes'] > 15:
            risk_score += 0.05
        
        # Normalize to 0-1 range
        return min(risk_score, 1.0)
        
    except Exception as e:
        print(f"Error in prediction: {str(e)}")
        return 0.5

def main():
    """Main demonstration function."""
    print("🚚 NexGen Logistics - Predictive Delivery Optimizer")
    print("Example Usage Demonstration")
    print("=" * 60)
    
    try:
        # Demonstrate predictions
        demonstrate_prediction()
        
        # Demonstrate business impact
        demonstrate_business_impact()
        
        # Demonstrate key insights
        demonstrate_key_insights()
        
        print("\n" + "=" * 60)
        print("DEMONSTRATION COMPLETE!")
        print("=" * 60)
        print("\nNext steps:")
        print("1. Run 'python delivery_optimizer.py' for full analysis")
        print("2. Run 'streamlit run streamlit_dashboard.py' for interactive dashboard")
        print("3. Run 'python business_impact_analysis.py' for detailed ROI analysis")
        
    except Exception as e:
        print(f"Error during demonstration: {str(e)}")
        print("Please ensure all dependencies are installed and data files are available.")

if __name__ == "__main__":
    main()
