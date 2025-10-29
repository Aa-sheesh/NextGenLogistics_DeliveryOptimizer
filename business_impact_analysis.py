"""
NexGen Logistics - Business Impact Analysis

Analyze the business impact of implementing the Predictive Delivery Optimizer
and calculate potential ROI.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

class BusinessImpactAnalyzer:
    def __init__(self, optimizer):
        """Initialize with the trained optimizer."""
        self.optimizer = optimizer
        self.combined_data = optimizer.combined_data
        
    def calculate_current_costs(self):
        """Calculate current costs due to delays."""
        delayed_orders = self.combined_data[self.combined_data['Is_Delayed'] == True]
        
        # Direct costs
        direct_costs = {
            'compensation_costs': len(delayed_orders) * 500,  # Average compensation per delayed order
            'additional_fuel_costs': delayed_orders['Delay_Days'].sum() * 200,  # Extra fuel per delay day
            'overtime_costs': len(delayed_orders) * 300,  # Overtime for delayed deliveries
            'customer_service_costs': len(delayed_orders) * 100,  # Customer service time
        }
        
        # Indirect costs
        indirect_costs = {
            'lost_customers': len(delayed_orders) * 0.1 * 2000,  # 10% of delayed customers leave, avg LTV 2000
            'reputation_damage': len(delayed_orders) * 50,  # Reputation impact cost
            'operational_inefficiency': len(delayed_orders) * 150,  # Operational disruption
        }
        
        total_direct = sum(direct_costs.values())
        total_indirect = sum(indirect_costs.values())
        
        return {
            'direct_costs': direct_costs,
            'indirect_costs': indirect_costs,
            'total_direct': total_direct,
            'total_indirect': total_indirect,
            'total_cost': total_direct + total_indirect
        }
    
    def calculate_optimization_benefits(self):
        """Calculate potential benefits from optimization."""
        delayed_orders = self.combined_data[self.combined_data['Is_Delayed'] == True]
        total_orders = len(self.combined_data)
        
        # Conservative estimates for improvement
        delay_reduction_rate = 0.3  # 30% reduction in delays
        preventable_delays = len(delayed_orders) * delay_reduction_rate
        
        # Benefits calculation
        benefits = {
            'reduced_compensation': preventable_delays * 500,
            'reduced_fuel_costs': preventable_delays * 200,
            'reduced_overtime': preventable_delays * 300,
            'reduced_customer_service': preventable_delays * 100,
            'retained_customers': preventable_delays * 0.1 * 2000,
            'improved_reputation': preventable_delays * 50,
            'operational_efficiency': preventable_delays * 150,
        }
        
        # Additional revenue from improved service
        additional_revenue = {
            'new_customers': total_orders * 0.05 * 1500,  # 5% growth from better reputation
            'premium_pricing': total_orders * 0.1 * 100,  # 10% premium for reliable service
            'repeat_orders': total_orders * 0.15 * 200,  # 15% increase in repeat orders
        }
        
        total_cost_savings = sum(benefits.values())
        total_revenue_increase = sum(additional_revenue.values())
        
        return {
            'cost_savings': benefits,
            'revenue_increase': additional_revenue,
            'total_cost_savings': total_cost_savings,
            'total_revenue_increase': total_revenue_increase,
            'total_benefits': total_cost_savings + total_revenue_increase
        }
    
    def calculate_implementation_costs(self):
        """Calculate implementation costs for the optimizer."""
        costs = {
            'development': 50000,  # Initial development cost
            'infrastructure': 15000,  # Cloud infrastructure and tools
            'training': 10000,  # Staff training
            'integration': 20000,  # System integration
            'maintenance_annual': 15000,  # Annual maintenance
        }
        
        return costs
    
    def calculate_roi(self, time_horizon_years=3):
        """Calculate ROI over specified time horizon."""
        current_costs = self.calculate_current_costs()
        benefits = self.calculate_optimization_benefits()
        implementation_costs = self.calculate_implementation_costs()
        
        # Annual benefits (assuming monthly data represents annual patterns)
        annual_benefits = benefits['total_benefits'] * 12  # Scale to annual
        annual_current_costs = current_costs['total_cost'] * 12
        
        # Implementation costs
        initial_investment = sum(implementation_costs.values()) - implementation_costs['maintenance_annual']
        annual_maintenance = implementation_costs['maintenance_annual']
        
        # ROI calculation
        roi_data = []
        cumulative_investment = initial_investment
        cumulative_benefits = 0
        
        for year in range(1, time_horizon_years + 1):
            cumulative_investment += annual_maintenance
            cumulative_benefits += annual_benefits
            
            roi = ((cumulative_benefits - cumulative_investment) / cumulative_investment) * 100
            roi_data.append({
                'Year': year,
                'Cumulative_Investment': cumulative_investment,
                'Cumulative_Benefits': cumulative_benefits,
                'Net_Benefit': cumulative_benefits - cumulative_investment,
                'ROI_Percentage': roi
            })
        
        return roi_data, {
            'initial_investment': initial_investment,
            'annual_benefits': annual_benefits,
            'annual_maintenance': annual_maintenance,
            'payback_period': initial_investment / annual_benefits
        }
    
    def create_business_impact_report(self):
        """Create comprehensive business impact report."""
        print("=" * 80)
        print("NEXGEN LOGISTICS - BUSINESS IMPACT ANALYSIS")
        print("=" * 80)
        
        # Current situation analysis
        current_costs = self.calculate_current_costs()
        print(f"\nCURRENT SITUATION ANALYSIS")
        print(f"   Total Orders Analyzed: {len(self.combined_data)}")
        print(f"   Delayed Orders: {self.combined_data['Is_Delayed'].sum()}")
        print(f"   Delay Rate: {self.combined_data['Is_Delayed'].mean():.1%}")
        
        print(f"\nCURRENT COSTS (Monthly)")
        print(f"   Direct Costs: ₹{current_costs['total_direct']:,.0f}")
        for cost_type, amount in current_costs['direct_costs'].items():
            print(f"     - {cost_type.replace('_', ' ').title()}: ₹{amount:,.0f}")
        
        print(f"   Indirect Costs: ₹{current_costs['total_indirect']:,.0f}")
        for cost_type, amount in current_costs['indirect_costs'].items():
            print(f"     - {cost_type.replace('_', ' ').title()}: ₹{amount:,.0f}")
        
        print(f"   Total Monthly Cost: ₹{current_costs['total_cost']:,.0f}")
        print(f"   Annual Cost: ₹{current_costs['total_cost'] * 12:,.0f}")
        
        # Optimization benefits
        benefits = self.calculate_optimization_benefits()
        print(f"\nOPTIMIZATION BENEFITS (Monthly)")
        print(f"   Cost Savings: ₹{benefits['total_cost_savings']:,.0f}")
        for benefit_type, amount in benefits['cost_savings'].items():
            print(f"     - {benefit_type.replace('_', ' ').title()}: ₹{amount:,.0f}")
        
        print(f"   Revenue Increase: ₹{benefits['total_revenue_increase']:,.0f}")
        for revenue_type, amount in benefits['revenue_increase'].items():
            print(f"     - {revenue_type.replace('_', ' ').title()}: ₹{amount:,.0f}")
        
        print(f"   Total Monthly Benefits: ₹{benefits['total_benefits']:,.0f}")
        print(f"   Annual Benefits: ₹{benefits['total_benefits'] * 12:,.0f}")
        
        # Implementation costs
        implementation_costs = self.calculate_implementation_costs()
        print(f"\nIMPLEMENTATION COSTS")
        for cost_type, amount in implementation_costs.items():
            print(f"   {cost_type.replace('_', ' ').title()}: ₹{amount:,.0f}")
        
        # ROI Analysis
        roi_data, roi_summary = self.calculate_roi()
        print(f"\nROI ANALYSIS (3-Year Horizon)")
        print(f"   Initial Investment: ₹{roi_summary['initial_investment']:,.0f}")
        print(f"   Annual Benefits: ₹{roi_summary['annual_benefits']:,.0f}")
        print(f"   Annual Maintenance: ₹{roi_summary['annual_maintenance']:,.0f}")
        print(f"   Payback Period: {roi_summary['payback_period']:.1f} years")
        
        print(f"\n   Year-by-Year ROI:")
        for year_data in roi_data:
            print(f"     Year {year_data['Year']}: {year_data['ROI_Percentage']:.1f}% ROI")
        
        # Key insights
        print(f"\nKEY INSIGHTS")
        print(f"   • Current delay costs: ₹{current_costs['total_cost'] * 12:,.0f} annually")
        print(f"   • Potential savings: ₹{benefits['total_benefits'] * 12:,.0f} annually")
        print(f"   • 3-year ROI: {roi_data[-1]['ROI_Percentage']:.1f}%")
        print(f"   • Break-even point: {roi_summary['payback_period']:.1f} years")
        
        return {
            'current_costs': current_costs,
            'benefits': benefits,
            'implementation_costs': implementation_costs,
            'roi_data': roi_data,
            'roi_summary': roi_summary
        }
    
    def create_visualizations(self):
        """Create business impact visualizations."""
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('NexGen Logistics - Business Impact Analysis', fontsize=16, fontweight='bold')
        
        # Current costs breakdown
        current_costs = self.calculate_current_costs()
        direct_costs = current_costs['direct_costs']
        indirect_costs = current_costs['indirect_costs']
        
        axes[0, 0].pie(direct_costs.values(), labels=[k.replace('_', ' ').title() for k in direct_costs.keys()], 
                      autopct='%1.1f%%', startangle=90)
        axes[0, 0].set_title('Current Direct Costs Breakdown')
        
        # Benefits breakdown
        benefits = self.calculate_optimization_benefits()
        cost_savings = benefits['cost_savings']
        revenue_increase = benefits['revenue_increase']
        
        axes[0, 1].pie(cost_savings.values(), labels=[k.replace('_', ' ').title() for k in cost_savings.keys()], 
                      autopct='%1.1f%%', startangle=90)
        axes[0, 1].set_title('Cost Savings Breakdown')
        
        # ROI over time
        roi_data, _ = self.calculate_roi()
        years = [d['Year'] for d in roi_data]
        roi_values = [d['ROI_Percentage'] for d in roi_data]
        
        axes[1, 0].plot(years, roi_values, marker='o', linewidth=2, markersize=8)
        axes[1, 0].set_title('ROI Over Time')
        axes[1, 0].set_xlabel('Year')
        axes[1, 0].set_ylabel('ROI (%)')
        axes[1, 0].grid(True, alpha=0.3)
        
        # Cost vs Benefits comparison
        categories = ['Current\nMonthly Cost', 'Optimization\nBenefits', 'Net\nBenefit']
        values = [current_costs['total_cost'], benefits['total_benefits'], 
                 benefits['total_benefits'] - current_costs['total_cost']]
        colors = ['red', 'green', 'blue']
        
        bars = axes[1, 1].bar(categories, values, color=colors, alpha=0.7)
        axes[1, 1].set_title('Cost vs Benefits Comparison (Monthly)')
        axes[1, 1].set_ylabel('Amount (₹)')
        
        # Add value labels on bars
        for bar, value in zip(bars, values):
            height = bar.get_height()
            axes[1, 1].text(bar.get_x() + bar.get_width()/2., height,
                           f'₹{value:,.0f}', ha='center', va='bottom')
        
        plt.tight_layout()
        plt.savefig('/home/aashish/Desktop/ofi ai/business_impact_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print("✓ Business impact visualizations saved as 'business_impact_analysis.png'")

def main():
    """Main execution function."""
    from delivery_optimizer import DeliveryOptimizer
    
    # Load the trained optimizer
    data_path = "/home/aashish/Desktop/ofi ai/Case study internship data"
    optimizer = DeliveryOptimizer(data_path)
    optimizer.load_data()
    optimizer.identify_delay_drivers()
    optimizer.engineer_features()
    optimizer.train_model()
    
    # Create business impact analyzer
    analyzer = BusinessImpactAnalyzer(optimizer)
    
    # Generate comprehensive report
    report = analyzer.create_business_impact_report()
    
    # Create visualizations
    analyzer.create_visualizations()
    
    print("\n" + "=" * 80)
    print("BUSINESS IMPACT ANALYSIS COMPLETE!")
    print("=" * 80)

if __name__ == "__main__":
    main()
