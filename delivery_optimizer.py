"""
NexGen Logistics - Predictive Delivery Optimizer

Analyze delivery performance data to identify delay drivers and
build a predictive model for delivery delays.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
from sklearn.preprocessing import LabelEncoder, StandardScaler
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class DeliveryOptimizer:
    def __init__(self, data_path):
        """Initialize the Delivery Optimizer with data path."""
        self.data_path = data_path
        self.orders = None
        self.delivery_perf = None
        self.routes = None
        self.vehicles = None
        self.customer_feedback = None
        self.cost_breakdown = None
        self.combined_data = None
        self.model = None
        self.feature_importance = None
        
    def load_data(self):
        """Load all CSV datasets."""
        print("Loading datasets...")
        
        # Load main datasets
        self.orders = pd.read_csv(f"{self.data_path}/orders.csv")
        self.delivery_perf = pd.read_csv(f"{self.data_path}/delivery_performance.csv")
        self.routes = pd.read_csv(f"{self.data_path}/routes_distance.csv")
        self.vehicles = pd.read_csv(f"{self.data_path}/vehicle_fleet.csv")
        
        # Load optional datasets
        try:
            self.customer_feedback = pd.read_csv(f"{self.data_path}/customer_feedback.csv")
            self.cost_breakdown = pd.read_csv(f"{self.data_path}/cost_breakdown.csv")
            print("✓ All datasets loaded successfully")
        except FileNotFoundError as e:
            print(f"⚠ Optional dataset not found: {e}")
            
        print(f"Orders: {len(self.orders)} records")
        print(f"Delivery Performance: {len(self.delivery_perf)} records")
        print(f"Routes: {len(self.routes)} records")
        print(f"Vehicles: {len(self.vehicles)} records")
        
    def explore_data(self):
        """Perform exploratory data analysis."""
        print("\n" + "="*50)
        print("EXPLORATORY DATA ANALYSIS")
        print("="*50)
        
        # Basic statistics
        print("\n1. ORDERS DATASET OVERVIEW:")
        print(f"   - Date range: {self.orders['Order_Date'].min()} to {self.orders['Order_Date'].max()}")
        print(f"   - Customer segments: {self.orders['Customer_Segment'].value_counts().to_dict()}")
        print(f"   - Priority levels: {self.orders['Priority'].value_counts().to_dict()}")
        print(f"   - Product categories: {self.orders['Product_Category'].value_counts().to_dict()}")
        print(f"   - Special handling: {self.orders['Special_Handling'].value_counts().to_dict()}")
        
        print("\n2. DELIVERY PERFORMANCE OVERVIEW:")
        print(f"   - Delivery status: {self.delivery_perf['Delivery_Status'].value_counts().to_dict()}")
        print(f"   - Quality issues: {self.delivery_perf['Quality_Issue'].value_counts().to_dict()}")
        print(f"   - Carriers: {self.delivery_perf['Carrier'].value_counts().to_dict()}")
        
        # Calculate delay statistics
        delay_stats = self.delivery_perf.groupby('Delivery_Status').agg({
            'Promised_Delivery_Days': 'mean',
            'Actual_Delivery_Days': 'mean',
            'Delivery_Cost_INR': 'mean',
            'Customer_Rating': 'mean'
        }).round(2)
        
        print("\n3. DELAY IMPACT ANALYSIS:")
        print(delay_stats)
        
        # Route analysis
        print("\n4. ROUTE ANALYSIS:")
        print(f"   - Average distance: {self.routes['Distance_KM'].mean():.2f} KM")
        print(f"   - Average traffic delay: {self.routes['Traffic_Delay_Minutes'].mean():.2f} minutes")
        print(f"   - Weather impact: {self.routes['Weather_Impact'].value_counts().to_dict()}")
        
        # Vehicle analysis
        print("\n5. VEHICLE FLEET ANALYSIS:")
        print(f"   - Vehicle types: {self.vehicles['Vehicle_Type'].value_counts().to_dict()}")
        print(f"   - Status distribution: {self.vehicles['Status'].value_counts().to_dict()}")
        print(f"   - Average age: {self.vehicles['Age_Years'].mean():.2f} years")
        
    def identify_delay_drivers(self):
        """Identify key factors driving delivery delays."""
        print("\n" + "="*50)
        print("DELAY DRIVER ANALYSIS")
        print("="*50)
        
        # Merge datasets for comprehensive analysis
        self.combined_data = self.orders.merge(self.delivery_perf, on='Order_ID')
        self.combined_data = self.combined_data.merge(self.routes, on='Order_ID')
        
        # Create delay indicator
        self.combined_data['Is_Delayed'] = self.combined_data['Delivery_Status'].isin(['Slightly-Delayed', 'Severely-Delayed'])
        self.combined_data['Delay_Days'] = self.combined_data['Actual_Delivery_Days'] - self.combined_data['Promised_Delivery_Days']
        
        print("\n1. DELAY RATE BY CATEGORY:")
        
        # Delay rate by customer segment
        delay_by_segment = self.combined_data.groupby('Customer_Segment')['Is_Delayed'].agg(['count', 'sum', 'mean']).round(3)
        delay_by_segment.columns = ['Total_Orders', 'Delayed_Orders', 'Delay_Rate']
        print("\n   By Customer Segment:")
        print(delay_by_segment)
        
        # Delay rate by priority
        delay_by_priority = self.combined_data.groupby('Priority')['Is_Delayed'].agg(['count', 'sum', 'mean']).round(3)
        delay_by_priority.columns = ['Total_Orders', 'Delayed_Orders', 'Delay_Rate']
        print("\n   By Priority Level:")
        print(delay_by_priority)
        
        # Delay rate by product category
        delay_by_category = self.combined_data.groupby('Product_Category')['Is_Delayed'].agg(['count', 'sum', 'mean']).round(3)
        delay_by_category.columns = ['Total_Orders', 'Delayed_Orders', 'Delay_Rate']
        print("\n   By Product Category:")
        print(delay_by_category)
        
        # Delay rate by special handling
        delay_by_handling = self.combined_data.groupby('Special_Handling')['Is_Delayed'].agg(['count', 'sum', 'mean']).round(3)
        delay_by_handling.columns = ['Total_Orders', 'Delayed_Orders', 'Delay_Rate']
        print("\n   By Special Handling:")
        print(delay_by_handling)
        
        # Delay rate by carrier
        delay_by_carrier = self.combined_data.groupby('Carrier')['Is_Delayed'].agg(['count', 'sum', 'mean']).round(3)
        delay_by_carrier.columns = ['Total_Orders', 'Delayed_Orders', 'Delay_Rate']
        print("\n   By Carrier:")
        print(delay_by_carrier)
        
        # Delay rate by weather impact
        delay_by_weather = self.combined_data.groupby('Weather_Impact')['Is_Delayed'].agg(['count', 'sum', 'mean']).round(3)
        delay_by_weather.columns = ['Total_Orders', 'Delayed_Orders', 'Delay_Rate']
        print("\n   By Weather Impact:")
        print(delay_by_weather)
        
        # Distance and traffic impact
        print("\n2. DISTANCE AND TRAFFIC IMPACT:")
        distance_analysis = self.combined_data.groupby('Is_Delayed').agg({
            'Distance_KM': ['mean', 'std'],
            'Traffic_Delay_Minutes': ['mean', 'std'],
            'Toll_Charges_INR': ['mean', 'std']
        }).round(2)
        print(distance_analysis)
        
        # Correlation analysis
        print("\n3. CORRELATION WITH DELAYS:")
        numeric_cols = ['Order_Value_INR', 'Distance_KM', 'Traffic_Delay_Minutes', 
                       'Toll_Charges_INR', 'Promised_Delivery_Days', 'Delay_Days']
        correlation = self.combined_data[numeric_cols].corr()['Delay_Days'].sort_values(ascending=False)
        print(correlation)
        
    def create_visualizations(self):
        """Create comprehensive visualizations for delay analysis."""
        print("\n" + "="*50)
        print("CREATING VISUALIZATIONS")
        print("="*50)
        
        # Set up the plotting area
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        fig.suptitle('NexGen Logistics - Delivery Delay Analysis', fontsize=16, fontweight='bold')
        
        # 1. Delay rate by customer segment
        delay_by_segment = self.combined_data.groupby('Customer_Segment')['Is_Delayed'].mean()
        axes[0, 0].bar(delay_by_segment.index, delay_by_segment.values, color=['#FF6B6B', '#4ECDC4', '#45B7D1'])
        axes[0, 0].set_title('Delay Rate by Customer Segment')
        axes[0, 0].set_ylabel('Delay Rate')
        axes[0, 0].tick_params(axis='x', rotation=45)
        
        # 2. Delay rate by priority
        delay_by_priority = self.combined_data.groupby('Priority')['Is_Delayed'].mean()
        axes[0, 1].bar(delay_by_priority.index, delay_by_priority.values, color=['#96CEB4', '#FFEAA7', '#DDA0DD'])
        axes[0, 1].set_title('Delay Rate by Priority Level')
        axes[0, 1].set_ylabel('Delay Rate')
        
        # 3. Distance vs Delay scatter plot
        axes[0, 2].scatter(self.combined_data['Distance_KM'], self.combined_data['Delay_Days'], 
                          alpha=0.6, c=self.combined_data['Is_Delayed'], cmap='RdYlBu_r')
        axes[0, 2].set_title('Distance vs Delay Days')
        axes[0, 2].set_xlabel('Distance (KM)')
        axes[0, 2].set_ylabel('Delay Days')
        
        # 4. Traffic delay impact
        delay_by_traffic = self.combined_data.groupby(pd.cut(self.combined_data['Traffic_Delay_Minutes'], 
                                                           bins=5))['Is_Delayed'].mean()
        axes[1, 0].bar(range(len(delay_by_traffic)), delay_by_traffic.values, color='#FF9F43')
        axes[1, 0].set_title('Delay Rate by Traffic Delay')
        axes[1, 0].set_ylabel('Delay Rate')
        axes[1, 0].set_xlabel('Traffic Delay Bins')
        
        # 5. Weather impact
        delay_by_weather = self.combined_data.groupby('Weather_Impact')['Is_Delayed'].mean()
        axes[1, 1].bar(delay_by_weather.index, delay_by_weather.values, color=['#A8E6CF', '#FFD93D', '#FF6B6B'])
        axes[1, 1].set_title('Delay Rate by Weather Impact')
        axes[1, 1].set_ylabel('Delay Rate')
        axes[1, 1].tick_params(axis='x', rotation=45)
        
        # 6. Carrier performance
        delay_by_carrier = self.combined_data.groupby('Carrier')['Is_Delayed'].mean()
        axes[1, 2].bar(delay_by_carrier.index, delay_by_carrier.values, color='#6C5CE7')
        axes[1, 2].set_title('Delay Rate by Carrier')
        axes[1, 2].set_ylabel('Delay Rate')
        axes[1, 2].tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        plt.savefig('/home/aashish/Desktop/ofi ai/delay_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print("✓ Visualizations saved as 'delay_analysis.png'")
        
    def engineer_features(self):
        """Engineer features for the predictive model."""
        print("\n" + "="*50)
        print("FEATURE ENGINEERING")
        print("="*50)
        
        # Create additional features
        self.combined_data['Order_Date'] = pd.to_datetime(self.combined_data['Order_Date'])
        self.combined_data['Order_DayOfWeek'] = self.combined_data['Order_Date'].dt.dayofweek
        self.combined_data['Order_Month'] = self.combined_data['Order_Date'].dt.month
        
        # Distance-based features
        self.combined_data['Distance_Category'] = pd.cut(self.combined_data['Distance_KM'], 
                                                        bins=[0, 200, 500, 1000, float('inf')], 
                                                        labels=['Short', 'Medium', 'Long', 'Very_Long'])
        
        # Traffic-based features
        self.combined_data['Traffic_Category'] = pd.cut(self.combined_data['Traffic_Delay_Minutes'], 
                                                       bins=[0, 10, 30, 60, float('inf')], 
                                                       labels=['Low', 'Medium', 'High', 'Very_High'])
        
        # Order value features
        self.combined_data['Order_Value_Category'] = pd.cut(self.combined_data['Order_Value_INR'], 
                                                           bins=[0, 1000, 5000, 10000, float('inf')], 
                                                           labels=['Low', 'Medium', 'High', 'Very_High'])
        
        # Route complexity (distance + traffic + weather)
        weather_impact_score = {'None': 0, 'Light_Rain': 1, 'Heavy_Rain': 2, 'Fog': 1, 'Storm': 3}
        self.combined_data['Weather_Score'] = self.combined_data['Weather_Impact'].map(weather_impact_score)
        self.combined_data['Route_Complexity'] = (
            self.combined_data['Distance_KM'] / 1000 + 
            self.combined_data['Traffic_Delay_Minutes'] / 60 + 
            self.combined_data['Weather_Score']
        )
        
        # Special handling impact
        handling_impact = {'None': 0, 'Fragile': 1, 'Hazmat': 2, 'Temperature_Controlled': 1}
        self.combined_data['Handling_Score'] = self.combined_data['Special_Handling'].map(handling_impact)
        
        print("✓ Feature engineering completed")
        print(f"   - Created {len(self.combined_data.columns)} features")
        print(f"   - Dataset shape: {self.combined_data.shape}")
        
    def train_model(self):
        """Train the delay prediction model."""
        print("\n" + "="*50)
        print("MODEL TRAINING")
        print("="*50)
        
        # Prepare features for modeling
        categorical_features = ['Customer_Segment', 'Priority', 'Product_Category', 'Special_Handling',
                              'Carrier', 'Weather_Impact', 'Distance_Category', 'Traffic_Category',
                              'Order_Value_Category']
        
        numeric_features = ['Order_Value_INR', 'Distance_KM', 'Traffic_Delay_Minutes', 'Toll_Charges_INR',
                          'Promised_Delivery_Days', 'Order_DayOfWeek', 'Order_Month', 'Route_Complexity',
                          'Handling_Score']
        
        # Encode categorical variables
        le_dict = {}
        for feature in categorical_features:
            le = LabelEncoder()
            self.combined_data[f'{feature}_encoded'] = le.fit_transform(self.combined_data[feature].astype(str))
            le_dict[feature] = le
        
        # Prepare final feature set
        feature_columns = [f'{f}_encoded' for f in categorical_features] + numeric_features
        X = self.combined_data[feature_columns].fillna(0)
        y = self.combined_data['Is_Delayed']
        
        # Split the data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
        
        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        # Train Random Forest model
        print("Training Random Forest model...")
        rf_model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
        rf_model.fit(X_train_scaled, y_train)
        
        # Train Logistic Regression model
        print("Training Logistic Regression model...")
        lr_model = LogisticRegression(random_state=42, max_iter=1000)
        lr_model.fit(X_train_scaled, y_train)
        
        # Evaluate models
        print("\nMODEL EVALUATION:")
        
        # Random Forest
        rf_pred = rf_model.predict(X_test_scaled)
        rf_prob = rf_model.predict_proba(X_test_scaled)[:, 1]
        rf_auc = roc_auc_score(y_test, rf_prob)
        
        print(f"\nRandom Forest:")
        print(f"  AUC Score: {rf_auc:.3f}")
        print(classification_report(y_test, rf_pred))
        
        # Logistic Regression
        lr_pred = lr_model.predict(X_test_scaled)
        lr_prob = lr_model.predict_proba(X_test_scaled)[:, 1]
        lr_auc = roc_auc_score(y_test, lr_prob)
        
        print(f"\nLogistic Regression:")
        print(f"  AUC Score: {lr_auc:.3f}")
        print(classification_report(y_test, lr_pred))
        
        # Choose best model
        if rf_auc > lr_auc:
            self.model = rf_model
            model_name = "Random Forest"
            print(f"\n✓ Best model: {model_name} (AUC: {rf_auc:.3f})")
        else:
            self.model = lr_model
            model_name = "Logistic Regression"
            print(f"\n✓ Best model: {model_name} (AUC: {lr_auc:.3f})")
        
        # Feature importance
        if hasattr(self.model, 'feature_importances_'):
            self.feature_importance = pd.DataFrame({
                'feature': feature_columns,
                'importance': self.model.feature_importances_
            }).sort_values('importance', ascending=False)
        else:
            self.feature_importance = pd.DataFrame({
                'feature': feature_columns,
                'importance': abs(self.model.coef_[0])
            }).sort_values('importance', ascending=False)
        
        print("\nTOP 10 MOST IMPORTANT FEATURES:")
        print(self.feature_importance.head(10))
        
        # Store preprocessing objects
        self.scaler = scaler
        self.le_dict = le_dict
        self.feature_columns = feature_columns
        
        return self.model, scaler, le_dict, feature_columns
    
    def generate_recommendations(self, order_data):
        """Generate recommendations for a given order."""
        recommendations = []
        
        # Analyze order characteristics
        if order_data['Distance_KM'] > 1000:
            recommendations.append("Consider using express delivery for long-distance orders")
        
        if order_data['Traffic_Delay_Minutes'] > 30:
            recommendations.append("High traffic expected - suggest alternative route or time slot")
        
        if order_data['Weather_Impact'] != 'None':
            recommendations.append("Weather conditions may cause delays - monitor closely")
        
        if order_data['Special_Handling'] in ['Fragile', 'Hazmat']:
            recommendations.append("Special handling required - ensure proper vehicle assignment")
        
        if order_data['Priority'] == 'Express':
            recommendations.append("Express order - prioritize and use fastest available route")
        
        return recommendations

def main():
    """Main execution function."""
    print("NexGen Logistics - Predictive Delivery Optimizer")
    print("=" * 60)
    
    # Initialize optimizer
    data_path = "/home/aashish/Desktop/ofi ai/Case study internship data"
    optimizer = DeliveryOptimizer(data_path)
    
    # Load and analyze data
    optimizer.load_data()
    optimizer.explore_data()
    optimizer.identify_delay_drivers()
    optimizer.create_visualizations()
    optimizer.engineer_features()
    optimizer.train_model()
    
    print("\n" + "="*60)
    print("ANALYSIS COMPLETE!")
    print("="*60)
    print("Next steps:")
    print("1. Review the generated visualizations")
    print("2. Build Streamlit dashboard")
    print("3. Implement real-time predictions")
    print("4. Create business impact analysis")

if __name__ == "__main__":
    main()
