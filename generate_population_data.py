import pandas as pd
import numpy as np
from datetime import datetime
import random

def generate_india_population_data():
    """
    Generate synthetic population data for India (1950-2023)
    """
    
    # Years from 1950 to 2023
    years = list(range(1950, 2024))
    
    # Base population in 1950 (in millions) - approximate actual values
    base_population_1950 = 376  # million
    
    # Growth rates (varied by decade to simulate real demographic transitions)
    growth_rates = {
        1950: 1.8, 1960: 2.1, 1970: 2.3, 1980: 2.2,
        1990: 2.0, 2000: 1.7, 2010: 1.4, 2020: 1.1
    }
    
    # Generate population data
    population_data = []
    current_pop = base_population_1950
    
    for i, year in enumerate(years):
        # Determine growth rate based on decade
        decade = (year // 10) * 10
        if decade in growth_rates:
            growth_rate = growth_rates[decade]
        else:
            growth_rate = 1.5  # default growth rate
        
        # Add some random variation to growth rate
        yearly_variation = np.random.normal(0, 0.1)
        actual_growth = growth_rate + yearly_variation
        
        # Calculate population for this year
        if year > 1950:
            current_pop *= (1 + actual_growth / 100)
        
        # Add demographic data
        # Gender distribution (slight male majority in India)
        male_percentage = 51.5 + np.random.normal(0, 0.2)
        female_percentage = 100 - male_percentage
        
        # Urban population percentage (increasing over time)
        urban_percentage = min(20 + (year - 1950) * 0.5, 35)
        urban_percentage += np.random.normal(0, 1)
        
        # Age distribution (simplified)
        # 0-14 years
        if year < 1970:
            children_percentage = 40 - (year - 1950) * 0.2
        elif year < 2000:
            children_percentage = 38 - (year - 1970) * 0.3
        else:
            children_percentage = 30 - (year - 2000) * 0.2
        
        children_percentage = max(20, min(45, children_percentage))
        
        # 65+ years
        elderly_percentage = max(3, min(8, 4 + (year - 1950) * 0.1))
        
        # Working age (15-64 years)
        working_age_percentage = 100 - children_percentage - elderly_percentage
        
        # Literacy rate (increasing over time)
        literacy_rate = min(18 + (year - 1950) * 0.8, 78)
        literacy_rate += np.random.normal(0, 1)
        
        # Life expectancy (increasing over time)
        life_expectancy = min(32 + (year - 1950) * 0.5, 70)
        life_expectancy += np.random.normal(0, 0.5)
        
        # Birth rate (declining over time)
        birth_rate = max(16, 45 - (year - 1950) * 0.4)
        birth_rate += np.random.normal(0, 0.5)
        
        # Death rate (declining over time)
        death_rate = max(6, 25 - (year - 1950) * 0.3)
        death_rate += np.random.normal(0, 0.3)
        
        population_data.append({
            'Year': year,
            'Population_Millions': round(current_pop, 2),
            'Population_Actual': round(current_pop * 1e6),  # Actual count
            'Growth_Rate': round(actual_growth, 2),
            'Male_Percentage': round(male_percentage, 2),
            'Female_Percentage': round(female_percentage, 2),
            'Urban_Percentage': round(urban_percentage, 2),
            'Rural_Percentage': round(100 - urban_percentage, 2),
            'Children_Percentage': round(children_percentage, 2),
            'Working_Age_Percentage': round(working_age_percentage, 2),
            'Elderly_Percentage': round(elderly_percentage, 2),
            'Literacy_Rate': round(literacy_rate, 2),
            'Life_Expectancy': round(life_expectancy, 1),
            'Birth_Rate': round(birth_rate, 2),
            'Death_Rate': round(death_rate, 2)
        })
    
    return pd.DataFrame(population_data)

def add_state_wise_data(years_range=(1950, 2023)):
    """
    Generate state-wise population data for major Indian states
    """
    states = [
        'Uttar Pradesh', 'Maharashtra', 'Bihar', 'West Bengal', 
        'Madhya Pradesh', 'Tamil Nadu', 'Rajasthan', 'Karnataka',
        'Gujarat', 'Andhra Pradesh', 'Odisha', 'Telangana',
        'Kerala', 'Jharkhand', 'Assam', 'Punjab', 'Haryana',
        'Chhattisgarh', 'Delhi', 'Jammu and Kashmir'
    ]
    
    state_data = []
    years = list(range(years_range[0], years_range[1] + 1, 10))  # Decadal data
    
    # Base populations for states in 1950 (approximate)
    base_populations = {
        'Uttar Pradesh': 60, 'Maharashtra': 32, 'Bihar': 29,
        'West Bengal': 26, 'Madhya Pradesh': 21, 'Tamil Nadu': 30,
        'Rajasthan': 16, 'Karnataka': 19, 'Gujarat': 16,
        'Andhra Pradesh': 31, 'Odisha': 15, 'Telangana': 18,
        'Kerala': 14, 'Jharkhand': 9, 'Assam': 9, 'Punjab': 9,
        'Haryana': 6, 'Chhattisgarh': 8, 'Delhi': 1.4, 'Jammu and Kashmir': 3.5
    }
    
    for state in states:
        current_pop = base_populations.get(state, 10)  # Default 10 million if not found
        
        for year in years:
            # State-specific growth variations
            if state in ['Bihar', 'Uttar Pradesh']:
                growth_factor = 1.0 + (year - 1950) * 0.015
            elif state in ['Kerala', 'Tamil Nadu']:
                growth_factor = 1.0 + (year - 1950) * 0.008
            else:
                growth_factor = 1.0 + (year - 1950) * 0.012
            
            population = current_pop * growth_factor
            
            # Add some randomness
            population *= (1 + np.random.normal(0, 0.05))
            
            state_data.append({
                'State': state,
                'Year': year,
                'Population_Millions': round(population, 2),
                'Population_Share': 0,  # Will calculate after aggregating
                'Growth_Rate': round(random.uniform(1.0, 2.5), 2)
            })
            
            if year > years_range[0]:
                current_pop = population
    
    df_state = pd.DataFrame(state_data)
    
    # Calculate population share for each year
    for year in years:
        year_mask = df_state['Year'] == year
        total_pop_year = df_state.loc[year_mask, 'Population_Millions'].sum()
        df_state.loc[year_mask, 'Population_Share'] = (
            df_state.loc[year_mask, 'Population_Millions'] / total_pop_year * 100
        ).round(2)
    
    return df_state

def generate_detailed_demographics():
    """
    Generate detailed demographic data for recent years
    """
    recent_years = list(range(2000, 2024))
    
    demographic_data = []
    
    # Age cohorts
    age_cohorts = ['0-4', '5-9', '10-14', '15-19', '20-24', '25-29', '30-34',
                   '35-39', '40-44', '45-49', '50-54', '55-59', '60-64',
                   '65-69', '70-74', '75-79', '80+']
    
    for year in recent_years:
        total_pop = 1000  # Base for percentages
        
        # Generate age distribution
        remaining = 100
        for i, cohort in enumerate(age_cohorts):
            if i < 3:  # Children
                percentage = random.uniform(4, 6)
            elif i < 10:  # Working age
                percentage = random.uniform(5, 8)
            else:  # Elderly
                percentage = random.uniform(2, 4)
            
            if remaining - percentage < 0:
                percentage = remaining
            remaining -= percentage
            
            demographic_data.append({
                'Year': year,
                'Age_Group': cohort,
                'Percentage': round(percentage, 2),
                'Male_Percentage': round(percentage * random.uniform(0.48, 0.52), 2),
                'Female_Percentage': round(percentage * random.uniform(0.48, 0.52), 2)
            })
    
    return pd.DataFrame(demographic_data)

if __name__ == "__main__":
    print("Generating India population data...")
    
    # Generate main population data
    df_main = generate_india_population_data()
    df_main.to_csv('india_population_data.csv', index=False)
    print(f"Main population data saved to 'india_population_data.csv'")
    
    # Generate state-wise data
    df_state = add_state_wise_data()
    df_state.to_csv('india_state_population.csv', index=False)
    print(f"State-wise data saved to 'india_state_population.csv'")
    
    # Generate detailed demographics
    df_demo = generate_detailed_demographics()
    df_demo.to_csv('india_demographics.csv', index=False)
    print(f"Detailed demographics saved to 'india_demographics.csv'")
    
    print("\nData generation complete! Files created:")
    print("1. india_population_data.csv - Main population metrics (1950-2023)")
    print("2. india_state_population.csv - State-wise population data")
    print("3. india_demographics.csv - Detailed age cohort data")