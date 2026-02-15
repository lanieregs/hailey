class SolarPanel:
    def __init__(self, wattage, efficiency):
        self.wattage = wattage
        self.efficiency = efficiency
    
    def calculate_output(self, sunlight_hours):
        """Calculate daily energy output in kWh"""
        return (self.wattage * sunlight_hours * self.efficiency) / 1000
    
    def calculate_monthly_output(self, sunlight_hours_per_day):
        """Calculate monthly energy output in kWh"""
        return self.calculate_output(sunlight_hours_per_day) * 30
    
    def calculate_annual_output(self, sunlight_hours_per_day):
        """Calculate annual energy output in kWh"""
        return self.calculate_output(sunlight_hours_per_day) * 365


# Example usage
panel = SolarPanel(wattage=300, efficiency=0.18)
daily_output = panel.calculate_output(5)  # 5 hours of sunlight
print(f"Daily output: {daily_output} kWh") 