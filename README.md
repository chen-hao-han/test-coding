# World Value Survey Data Analytics - Teaching Repository

This repository is designed for teaching data analytics of public opinion data using the World Value Survey (WVS) dataset.

## Overview

The World Value Survey is a global research project that explores people's values and beliefs, how they change over time, and what social and political impact they have. This teaching repository provides sample data and code to help students learn basic data analysis and visualization techniques.

## Repository Structure

```
.
├── data/
│   └── wvs_sample_data.csv        # Sample World Value Survey data
├── analyze_wvs.py                 # Main Python script for analysis
├── wvs_analysis.ipynb             # Jupyter notebook for interactive exploration
├── requirements.txt               # Python dependencies
├── .devcontainer/
│   └── devcontainer.json          # GitHub Codespace configuration
└── README.md                      # This file
```

## Getting Started

### Option 1: Using GitHub Codespace (Recommended for Students)

1. Click the green "Code" button on GitHub
2. Select "Codespaces" tab
3. Click "Create codespace on main" (or your branch)
4. Wait for the environment to set up automatically
5. The dependencies will be installed automatically via the devcontainer configuration

### Option 2: Local Setup

1. Clone this repository:
   ```bash
   git clone https://github.com/chen-hao-han/test-coding.git
   cd test-coding
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Use

### Running the Analysis Script

Execute the main analysis script to perform all analyses and generate visualizations:

```bash
python analyze_wvs.py
```

This will:
- Load the WVS sample data
- Perform exploratory data analysis
- Analyze happiness and demographic patterns
- Generate visualizations (saved as PNG files)

### Using the Jupyter Notebook

For interactive exploration and learning:

1. Start Jupyter:
   ```bash
   jupyter notebook
   ```

2. Open `wvs_analysis.ipynb` in your browser

3. Run cells sequentially to explore the data

The notebook includes:
- Step-by-step data loading and exploration
- Various analysis techniques
- Multiple visualization examples
- Exercise sections for practice

## Dataset Description

The sample dataset (`data/wvs_sample_data.csv`) contains the following variables:

- **country**: Country of the respondent
- **age**: Age of the respondent
- **gender**: Gender (Male/Female)
- **education**: Education level (Primary/High school/University)
- **happiness**: Self-reported happiness level
- **life_satisfaction**: Life satisfaction score (1-10)
- **trust_in_people**: Trust in people score (1-4)
- **political_interest**: Level of interest in politics
- **income_level**: Income level (Low/Medium/High)

## Learning Objectives

By working with this repository, students will learn to:

1. **Load and explore data** using pandas
2. **Perform basic statistical analysis**:
   - Descriptive statistics
   - Group-by operations
   - Cross-tabulations
3. **Create visualizations**:
   - Bar charts
   - Histograms
   - Pie charts
   - Scatter plots
   - Box plots
   - Heatmaps
4. **Analyze public opinion data**:
   - Compare across countries
   - Examine demographic patterns
   - Explore relationships between variables

## Modifying the Code

Students are encouraged to:

- Add new analysis functions in `analyze_wvs.py`
- Create additional visualizations
- Filter data for specific countries or demographics
- Experiment with different statistical techniques
- Add your own data files in the `data/` directory

### Example Modifications

**Filter data for a specific country:**
```python
usa_data = df[df['country'] == 'USA']
```

**Calculate custom statistics:**
```python
avg_satisfaction_by_education = df.groupby('education')['life_satisfaction'].mean()
```

**Create a new visualization:**
```python
plt.figure(figsize=(10, 6))
df.boxplot(column='age', by='country')
plt.show()
```

## Dependencies

- pandas >= 2.0.0
- numpy >= 1.24.0
- matplotlib >= 3.7.0
- seaborn >= 0.12.0
- jupyter >= 1.0.0

## Contributing

This is a teaching repository. Students and instructors are welcome to:
- Report issues
- Suggest improvements
- Share additional analysis examples
- Add new sample datasets

## License

This repository is for educational purposes.

## Resources

- [World Values Survey Official Website](http://www.worldvaluessurvey.org/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Documentation](https://matplotlib.org/stable/contents.html)
- [Seaborn Documentation](https://seaborn.pydata.org/)

## Contact

For questions about this teaching repository, please open an issue on GitHub.
