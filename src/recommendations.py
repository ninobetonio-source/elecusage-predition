"""
Recommendation System Module
Provides energy-saving recommendations based on predictions.
"""

from typing import List, Dict


class RecommendationEngine:
    """Generate energy-saving recommendations based on electricity consumption prediction."""
    
    # Energy-saving recommendations
    RECOMMENDATIONS = {
        'ac': {
            'title': 'AC Usage Optimization',
            'tips': [
                'Set thermostat to 24-26°C instead of 20-22°C',
                'Use AC only during peak hours (9 PM - 6 AM)',
                'Clean AC filters monthly for better efficiency',
                'Keep doors and windows closed while AC is on',
                'Use ceiling fans to circulate cool air',
                'Install window shades or curtains to reduce heat'
            ]
        },
        'appliances': {
            'title': 'Energy-Saving Appliances',
            'tips': [
                'Replace old appliances with Energy Star certified models',
                'Unplug devices when not in use (phantom power drain)',
                'Use load-appropriate washing machine and dishwasher settings',
                'Choose LED bulbs over incandescent (80% more efficient)',
                'Install solar panels if budget allows',
                'Use energy-efficient refrigerators (older models use 2-3x more energy)'
            ]
        },
        'high_power': {
            'title': 'High-Power Appliance Management',
            'tips': [
                'Avoid using multiple high-power devices simultaneously',
                'Reduce usage time for electric heaters and ovens',
                'Use pressure cookers instead of regular cooking pots',
                'Dry clothes naturally instead of using electric dryer',
                'Turn off TV, computers, and monitors when not in use',
                'Limit use of high-power entertainment systems'
            ]
        },
        'timing': {
            'title': 'Usage Time Optimization',
            'tips': [
                'Shift energy-intensive tasks to off-peak hours (night)',
                'Avoid peak hours usually between 4 PM - 9 PM',
                'Use appliances during daylight hours when possible',
                'Schedule heavy loads (laundry, dishwasher) at night',
                'Check with your utility for time-of-use rates',
                'Plan meals ahead to minimize cooking time'
            ]
        },
        'general': {
            'title': 'General Energy Conservation',
            'tips': [
                'Conduct a home energy audit to identify waste areas',
                'Improve home insulation to reduce heating/cooling needs',
                'Use programmable or smart thermostats',
                'Fix water leaks promptly (affects pumping energy)',
                'Install motion sensors for lights in less-used areas',
                'Monitor your electricity usage regularly using utility app'
            ]
        }
    }
    
    def __init__(self):
        """Initialize the recommendation engine."""
        pass
    
    def generate_recommendations(self, prediction: int, confidence: float, 
                                 feature_values: Dict = None) -> Dict:
        """
        Generate energy-saving recommendations based on prediction.
        
        Args:
            prediction: Model prediction (0: Normal, 1: High Consumption)
            confidence: Confidence score of prediction
            feature_values: Dictionary of input feature values
            
        Returns:
            Dictionary with recommendations
        """
        if prediction == 0:
            # Normal consumption - maintenance recommendations
            return self._get_maintenance_recommendations(confidence)
        else:
            # High consumption - urgent recommendations
            return self._get_urgent_recommendations(confidence, feature_values)
    
    def _get_urgent_recommendations(self, confidence: float, 
                                    feature_values: Dict = None) -> Dict:
        """
        Get urgent recommendations for high consumption.
        
        Args:
            confidence: Confidence score
            feature_values: Dictionary of feature values
            
        Returns:
            Dictionary with urgent recommendations
        """
        recommendations = {
            'status': 'HIGH CONSUMPTION ALERT',
            'severity': 'High' if confidence > 80 else 'Medium',
            'message': f'Your electricity consumption is HIGH (Confidence: {confidence:.1f}%)',
            'priority_actions': [
                '🔴 IMMEDIATE: Reduce AC usage on hot days',
                '🔴 IMMEDIATE: Unplug unused devices',
                '🔴 IMMEDIATE: Switch off high-power appliances',
                '🟡 SHORT-TERM: Install energy-saving appliances',
                '🟡 SHORT-TERM: Optimize usage timing to off-peak hours'
            ],
            'recommendations_by_category': {}
        }
        
        # Add category-wise recommendations
        for category in ['ac', 'appliances', 'high_power', 'timing', 'general']:
            recommendations['recommendations_by_category'][category] = \
                self.RECOMMENDATIONS[category]
        
        # Add specific insights if feature values provided
        if feature_values:
            recommendations['specific_insights'] = \
                self._generate_specific_insights(feature_values)
        
        return recommendations
    
    def _get_maintenance_recommendations(self, confidence: float) -> Dict:
        """
        Get maintenance recommendations for normal consumption.
        
        Args:
            confidence: Confidence score
            
        Returns:
            Dictionary with maintenance recommendations
        """
        return {
            'status': 'NORMAL CONSUMPTION',
            'message': f'Your electricity consumption is NORMAL (Confidence: {confidence:.1f}%)',
            'suggestions': [
                '✅ Maintain your current energy usage patterns',
                '📊 Continue monitoring electricity bills',
                '💡 Implement general energy conservation tips',
                '🔍 Annual energy audit to maintain efficiency',
                '📱 Use smart meters to track consumption'
            ],
            'maintenance_tips': self.RECOMMENDATIONS['general'],
            'note': 'Keep up the good work! Regular maintenance helps maintain optimal consumption levels.'
        }
    
    def _generate_specific_insights(self, feature_values: Dict) -> List[str]:
        """
        Generate specific insights based on input features.
        
        Args:
            feature_values: Dictionary of feature values
            
        Returns:
            List of specific insights
        """
        insights = []
        
        # Check hours per day
        if 'hours_per_day' in feature_values:
            hours = feature_values['hours_per_day']
            if hours > 8:
                insights.append(f"⚠️ High daily usage ({hours:.1f}h/day) - Try reducing to 6-8 hours")
        
        # Check number of AC units
        if 'num_aircon' in feature_values:
            num_ac = feature_values['num_aircon']
            if num_ac > 2:
                insights.append(f"❄️ Multiple AC units ({num_ac}) in use - Use only necessary units")
        
        # Check high power usage flag
        if 'high_power_usage' in feature_values:
            if feature_values['high_power_usage'] == 1:
                insights.append("⚡ High-power appliances detected - Limit simultaneous usage")
        
        # Check energy-saving appliances
        if 'energy_saving_appliances' in feature_values:
            if feature_values['energy_saving_appliances'] == 0:
                insights.append("🔄 No energy-saving appliances - Consider upgrading to efficient models")
        
        # Check household size
        if 'household_size' in feature_values:
            size = feature_values['household_size']
            if size > 5:
                insights.append(f"👨‍👩‍👧‍👦 Large household ({size} members) - Education on energy conservation recommended")
        
        # Check previous bill
        if 'previous_bill' in feature_values:
            bill = feature_values['previous_bill']
            if bill > 3500:
                insights.append(f"💰 High previous bill (${bill:.0f}) - Urgent optimization needed")
        
        return insights if insights else ["Check all parameters of your electricity usage"]
    
    def get_all_recommendations(self) -> Dict:
        """
        Get all available recommendations.
        
        Returns:
            Dictionary with all recommendation categories
        """
        return self.RECOMMENDATIONS
    
    def get_recommendation_category(self, category: str) -> Dict:
        """
        Get recommendations for a specific category.
        
        Args:
            category: Category name (ac, appliances, high_power, timing, general)
            
        Returns:
            Dictionary with category recommendations
        """
        if category in self.RECOMMENDATIONS:
            return self.RECOMMENDATIONS[category]
        else:
            return {'error': f'Category "{category}" not found'}


if __name__ == "__main__":
    # Example usage
    engine = RecommendationEngine()
    
    # Test high consumption scenario
    print("=" * 60)
    print("HIGH CONSUMPTION SCENARIO")
    print("=" * 60)
    high_recommendations = engine.generate_recommendations(
        prediction=1,
        confidence=85.5,
        feature_values={
            'hours_per_day': 9.5,
            'num_aircon': 3,
            'high_power_usage': 1,
            'energy_saving_appliances': 0,
            'household_size': 6,
            'previous_bill': 4000
        }
    )
    
    print(f"Status: {high_recommendations['status']}")
    print(f"Message: {high_recommendations['message']}")
    print(f"\nPriority Actions:")
    for action in high_recommendations['priority_actions']:
        print(f"  {action}")
    
    # Test normal consumption scenario
    print("\n" + "=" * 60)
    print("NORMAL CONSUMPTION SCENARIO")
    print("=" * 60)
    normal_recommendations = engine.generate_recommendations(
        prediction=0,
        confidence=92.3
    )
    
    print(f"Status: {normal_recommendations['status']}")
    print(f"Message: {normal_recommendations['message']}")
    print(f"\nSuggestions:")
    for suggestion in normal_recommendations['suggestions']:
        print(f"  {suggestion}")
