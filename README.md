# NexGen Logistics - Predictive Delivery Optimizer

A comprehensive machine learning solution for predicting delivery delays and optimizing logistics operations for NexGen Logistics.

## Overview

This project implements a **Predictive Delivery Optimizer** that analyzes delivery performance data to:
- Predict delay risks for new orders
- Identify key delay drivers
- Provide actionable recommendations
- Generate business impact analysis
- Offer interactive visualizations

## Key Features

- **Machine Learning Model**: Random Forest classifier for delay prediction
- **Interactive Dashboard**: Streamlit-based web application
- **Business Analytics**: ROI analysis and cost-benefit calculations
- **Real-time Predictions**: Risk assessment for new orders
- **Comprehensive Visualizations**: 4+ interactive charts and graphs
- **Export Functionality**: Download analysis reports

## Business Impact

- **Current Delay Rate**: 46.7% of orders experience delays
- **Annual Cost Impact**: ₹1.48M due to delays
- **Projected ROI**: 1,153.6% over 3 years
- **Payback Period**: 0.2 years
- **Potential Savings**: ₹585,000 annually

## Project Structure

```
├── Case study internship data/          # Dataset files
│   ├── orders.csv
│   ├── delivery_performance.csv
│   ├── routes_distance.csv
│   ├── vehicle_fleet.csv
│   ├── customer_feedback.csv
│   └── cost_breakdown.csv
├── delivery_optimizer.py               # Main analysis engine
├── streamlit_dashboard.py              # Interactive dashboard
├── business_impact_analysis.py         # ROI and cost analysis
├── requirements.txt                    # Python dependencies
├── INNOVATION_BRIEF.md                 # Comprehensive documentation
└── README.md                          # This file
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Clone/Download the Project
```bash
# Navigate to the project directory
cd "/home/aashish/Desktop/ofi ai"
```

### Step 2: Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Verify Installation
```bash
python -c "import pandas, streamlit, sklearn; print('All packages installed successfully!')"
```

## Usage

### 1. Run Data Analysis
```bash
source venv/bin/activate
python delivery_optimizer.py
```

This will:
- Load and analyze all datasets
- Identify delay drivers
- Train the prediction model
- Generate visualizations
- Save analysis results

### 2. Launch Interactive Dashboard
```bash
source venv/bin/activate
streamlit run streamlit_dashboard.py
```

The dashboard will open in your browser at `http://localhost:8501`

### 3. Generate Business Impact Analysis
```bash
source venv/bin/activate
python business_impact_analysis.py
```

This will:
- Calculate current costs and potential savings
- Generate ROI projections
- Create business impact visualizations
- Output comprehensive financial analysis

## Dashboard Features

### Overview Tab
- Key performance metrics
- Summary statistics
- Delay rate analysis
- Customer satisfaction scores

### Analysis Tab
- Interactive delay analysis charts
- Route performance visualization
- Feature importance analysis
- Carrier comparison

### Predictions Tab
- Real-time delay risk prediction
- Order input form
- Risk level assessment
- Probability scoring

### Recommendations Tab
- Order-specific recommendations
- General optimization strategies
- Export functionality
- Best practices guide

## Key Insights

### Top Delay Drivers
1. **Hazmat Shipments**: 71.4% delay rate
2. **GlobalTransit Carrier**: 63.6% delay rate
3. **Electronics Category**: 59.1% delay rate
4. **Heavy Rain Conditions**: 50% delay rate

### Best Performing Areas
1. **Books Category**: 26.1% delay rate
2. **QuickShip Carrier**: 25.8% delay rate
3. **Fog Conditions**: 16.7% delay rate

### Model Performance
- **Algorithm**: Random Forest Classifier
- **AUC Score**: 0.393
- **Key Features**: Order Value, Distance, Carrier, Traffic
- **Training Data**: 150 historical orders

## Recommendations

### Immediate Actions
1. **Reduce GlobalTransit Usage**: Switch to QuickShip for better performance
2. **Weather-Aware Routing**: Implement real-time weather monitoring
3. **Special Handling Protocols**: Enhanced procedures for Hazmat and Electronics
4. **Customer Communication**: Proactive delay notifications

### Long-term Strategy
1. **Model Enhancement**: Collect more data for improved accuracy
2. **Real-time Integration**: Connect to live order management systems
3. **Advanced Analytics**: Implement deep learning models
4. **IoT Integration**: Real-time vehicle and route monitoring

## Business Case

### Current Situation
- **Monthly Delay Cost**: ₹123,400
- **Annual Impact**: ₹1,480,800
- **Customer Satisfaction**: 3.1/5 for delayed orders

### Optimization Benefits
- **Monthly Savings**: ₹48,750
- **Annual Benefits**: ₹585,000
- **Implementation Cost**: ₹95,000
- **ROI**: 1,153.6% over 3 years

## Technical Details

### Data Sources
- **Orders**: 200 records with customer segments, priorities, product categories
- **Delivery Performance**: 150 records with status, ratings, quality issues
- **Routes**: 150 records with distance, traffic, weather data
- **Vehicles**: 50 records with capacity, efficiency, status
- **Customer Feedback**: Satisfaction and feedback data
- **Cost Breakdown**: Detailed cost analysis per order

### Model Architecture
- **Feature Engineering**: 32 engineered features
- **Preprocessing**: Label encoding, scaling, categorical handling
- **Validation**: 80/20 train-test split
- **Evaluation**: AUC, precision, recall, F1-score

### Technology Stack
- **Python**: Core programming language
- **Pandas**: Data manipulation
- **Scikit-learn**: Machine learning
- **Streamlit**: Web application
- **Plotly**: Interactive visualizations
- **Matplotlib/Seaborn**: Static charts

## Example Usage

### Predicting Delay Risk
1. Open the Streamlit dashboard
2. Navigate to the "Predictions" tab
3. Fill in order details:
   - Customer segment: Enterprise
   - Priority: Express
   - Product category: Electronics
   - Carrier: QuickShip
   - Distance: 500 KM
4. Click "Predict Delay Risk"
5. Review the risk assessment and recommendations

### Analyzing Performance
1. Go to the "Analysis" tab
2. View delay rate by customer segment
3. Examine carrier performance
4. Analyze distance vs delay correlation
5. Review feature importance

## Troubleshooting

### Common Issues

**Import Errors**
```bash
# Ensure virtual environment is activated
source venv/bin/activate
pip install -r requirements.txt
```

**Streamlit Not Starting**
```bash
# Check if port 8501 is available
streamlit run streamlit_dashboard.py --server.port 8502
```

**Data Loading Issues**
```bash
# Verify data files are in correct location
ls "Case study internship data/"
```

**Model Training Errors**
```bash
# Check Python version (requires 3.8+)
python --version
```

## Support

For technical support or questions:
1. Check the troubleshooting section above
2. Review the INNOVATION_BRIEF.md for detailed documentation
3. Ensure all dependencies are properly installed
4. Verify data files are in the correct location

## License

This project is developed for NexGen Logistics as part of a case study internship. All rights reserved.

## Future Enhancements

1. **Real-time Data Integration**: Connect to live order management systems
2. **Advanced ML Models**: Implement deep learning and ensemble methods
3. **Mobile Application**: Develop mobile app for field operations
4. **API Development**: Create REST API for third-party integrations
5. **Automated Alerts**: Implement real-time notification system

---
