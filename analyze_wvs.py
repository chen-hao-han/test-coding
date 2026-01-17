"""
World Value Survey Data Analytics
===================================
This script demonstrates basic data analysis and visualization of World Value Survey data.
Designed for teaching purposes in a data analytics course.

Author: Teaching Materials
Date: 2024
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)


def load_data(filepath='data/wvs_sample_data.csv'):
    """
    Load the World Value Survey data from CSV file.
    
    Parameters:
    -----------
    filepath : str
        Path to the CSV file containing WVS data
        
    Returns:
    --------
    pandas.DataFrame
        Loaded data as a DataFrame
    """
    print(f"Loading data from {filepath}...")
    df = pd.read_csv(filepath)
    print(f"Data loaded successfully! Shape: {df.shape}")
    print(f"Columns: {', '.join(df.columns)}")
    return df


def explore_data(df):
    """
    Perform basic exploratory data analysis.
    
    Parameters:
    -----------
    df : pandas.DataFrame
        The data to explore
    """
    print("\n" + "="*50)
    print("BASIC DATA EXPLORATION")
    print("="*50)
    
    # Display first few rows
    print("\nFirst 5 rows:")
    print(df.head())
    
    # Display basic statistics
    print("\nBasic Statistics:")
    print(df.describe())
    
    # Display data types
    print("\nData Types:")
    print(df.dtypes)
    
    # Check for missing values
    print("\nMissing Values:")
    print(df.isnull().sum())
    
    # Value counts for categorical variables
    print("\nCountry Distribution:")
    print(df['country'].value_counts())
    
    print("\nGender Distribution:")
    print(df['gender'].value_counts())
    
    print("\nEducation Level Distribution:")
    print(df['education'].value_counts())


def analyze_happiness(df):
    """
    Analyze happiness levels across different dimensions.
    
    Parameters:
    -----------
    df : pandas.DataFrame
        The data containing happiness information
    """
    print("\n" + "="*50)
    print("HAPPINESS ANALYSIS")
    print("="*50)
    
    # Happiness by country
    print("\nAverage Life Satisfaction by Country:")
    country_happiness = df.groupby('country')['life_satisfaction'].mean().sort_values(ascending=False)
    print(country_happiness)
    
    # Happiness by education level
    print("\nAverage Life Satisfaction by Education Level:")
    education_happiness = df.groupby('education')['life_satisfaction'].mean().sort_values(ascending=False)
    print(education_happiness)
    
    # Happiness by gender
    print("\nAverage Life Satisfaction by Gender:")
    gender_happiness = df.groupby('gender')['life_satisfaction'].mean()
    print(gender_happiness)
    
    # Cross-tabulation
    print("\nHappiness Level Distribution:")
    print(pd.crosstab(df['happiness'], df['gender'], margins=True))


def analyze_demographics(df):
    """
    Analyze demographic patterns in the data.
    
    Parameters:
    -----------
    df : pandas.DataFrame
        The data containing demographic information
    """
    print("\n" + "="*50)
    print("DEMOGRAPHIC ANALYSIS")
    print("="*50)
    
    # Age statistics by country
    print("\nAge Statistics by Country:")
    age_stats = df.groupby('country')['age'].agg(['mean', 'median', 'min', 'max'])
    print(age_stats)
    
    # Education by country
    print("\nEducation Distribution by Country:")
    education_by_country = pd.crosstab(df['country'], df['education'])
    print(education_by_country)


def create_visualizations(df):
    """
    Create various visualizations of the WVS data.
    
    Parameters:
    -----------
    df : pandas.DataFrame
        The data to visualize
    """
    print("\n" + "="*50)
    print("CREATING VISUALIZATIONS")
    print("="*50)
    
    # Create a figure with multiple subplots
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    
    # 1. Life Satisfaction by Country (Bar Chart)
    country_satisfaction = df.groupby('country')['life_satisfaction'].mean().sort_values(ascending=False)
    axes[0, 0].barh(country_satisfaction.index, country_satisfaction.values, color='skyblue')
    axes[0, 0].set_xlabel('Average Life Satisfaction')
    axes[0, 0].set_title('Average Life Satisfaction by Country')
    axes[0, 0].grid(axis='x', alpha=0.3)
    
    # 2. Age Distribution (Histogram)
    axes[0, 1].hist(df['age'], bins=20, color='lightcoral', edgecolor='black')
    axes[0, 1].set_xlabel('Age')
    axes[0, 1].set_ylabel('Frequency')
    axes[0, 1].set_title('Age Distribution')
    axes[0, 1].grid(axis='y', alpha=0.3)
    
    # 3. Happiness Distribution (Pie Chart)
    happiness_counts = df['happiness'].value_counts()
    axes[1, 0].pie(happiness_counts.values, labels=happiness_counts.index, autopct='%1.1f%%', 
                   colors=['#ff9999', '#66b3ff', '#99ff99', '#ffcc99'])
    axes[1, 0].set_title('Happiness Level Distribution')
    
    # 4. Trust vs Life Satisfaction (Scatter Plot)
    axes[1, 1].scatter(df['trust_in_people'], df['life_satisfaction'], alpha=0.5, color='green')
    axes[1, 1].set_xlabel('Trust in People')
    axes[1, 1].set_ylabel('Life Satisfaction')
    axes[1, 1].set_title('Trust in People vs Life Satisfaction')
    axes[1, 1].grid(alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('wvs_analysis.png', dpi=300, bbox_inches='tight')
    print("Visualizations saved as 'wvs_analysis.png'")
    plt.show()
    
    # Additional visualization: Box plot for life satisfaction by education
    plt.figure(figsize=(10, 6))
    df.boxplot(column='life_satisfaction', by='education', ax=plt.gca())
    plt.xlabel('Education Level')
    plt.ylabel('Life Satisfaction')
    plt.title('Life Satisfaction by Education Level')
    plt.suptitle('')  # Remove the automatic title
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('satisfaction_by_education.png', dpi=300, bbox_inches='tight')
    print("Education analysis saved as 'satisfaction_by_education.png'")
    plt.show()
    
    # Heatmap: Correlation matrix
    plt.figure(figsize=(8, 6))
    # Select only numeric columns for correlation
    numeric_cols = ['age', 'life_satisfaction', 'trust_in_people']
    correlation_matrix = df[numeric_cols].corr()
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, 
                square=True, linewidths=1, cbar_kws={"shrink": 0.8})
    plt.title('Correlation Matrix of Numeric Variables')
    plt.tight_layout()
    plt.savefig('correlation_matrix.png', dpi=300, bbox_inches='tight')
    print("Correlation matrix saved as 'correlation_matrix.png'")
    plt.show()


def main():
    """
    Main function to run the complete analysis pipeline.
    """
    print("="*50)
    print("WORLD VALUE SURVEY DATA ANALYTICS")
    print("="*50)
    
    # Step 1: Load data
    df = load_data()
    
    # Step 2: Explore data
    explore_data(df)
    
    # Step 3: Analyze happiness
    analyze_happiness(df)
    
    # Step 4: Analyze demographics
    analyze_demographics(df)
    
    # Step 5: Create visualizations
    create_visualizations(df)
    
    print("\n" + "="*50)
    print("ANALYSIS COMPLETE!")
    print("="*50)
    print("\nGenerated files:")
    print("  - wvs_analysis.png")
    print("  - satisfaction_by_education.png")
    print("  - correlation_matrix.png")


if __name__ == "__main__":
    main()
