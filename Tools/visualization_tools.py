from matplotlib import pyplot as plt
from datetime import datetime
import matplotlib
import statsmodels.api as sm
import seaborn as sns
import re
import pandas as pd

# Function to create pivot table and plots
def analyze_distribution_by_month(data, category_column):
    # Define colors for MTS_Classification
    mts_classification_translation_dict_hospital_1 = {
        '1_red': 'red',
        '2_orange': 'orange',
        '3_yellow': 'gold',
        '4_green': 'green',
        '5_blue': 'blue',
    }
    mts_classification_translation_dict_hospital_2 = {
        '1_2_red_orange': 'red',
        '3_yellow': 'gold',
        '4_green': 'green',
        '5_blue': 'blue',
        'x_directPhysicianExamination': 'blueviolet'
    }

    # Create pivot table
    pivot_table = data.pivot_table(index=category_column, 
                                   columns='Year_Month', 
                                   values='ED_Admission_TimeStamp', 
                                   aggfunc='count', 
                                   fill_value=0)
    pivot_table = pivot_table.loc[pivot_table.sum(axis=1).sort_values(ascending=False).index]

    # Calculate percentage distribution for the stacked bar plot
    percentage_table = pivot_table.div(pivot_table.sum(axis=0), axis=1) * 100

    # Get custom colors mapped correctly to the pivot table index
    custom_colors = None
    if category_column == 'MTS_Classification':
        if '1_2_red_orange' in pivot_table.index:
            custom_colors = [mts_classification_translation_dict_hospital_2.get(cat, 'gray') for cat in pivot_table.index]
        else:
            custom_colors = [mts_classification_translation_dict_hospital_1.get(cat, 'gray') for cat in pivot_table.index]

    # Create subplots
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))

    # Line plot on the left
    ax1 = pivot_table.T.plot(ax=axes[0], marker='o', color=custom_colors if custom_colors else None)
    year_starts = [i for i, col in enumerate(pivot_table.columns) if col.endswith('/01')]
    for year_start in year_starts:
        ax1.axvline(x=year_start, color='black', linestyle='--', linewidth=0.8)
        
    # Add shaded areas (axvspan)
    col_labels = list(pivot_table.columns)
    def get_index(label):
        try:
            return col_labels.index(label)
        except ValueError:
            return None

    span1_start = get_index('2020/03')
    span1_end = get_index('2020/05')
    span2_start = get_index('2020/11')
    span2_end = get_index('2021/05')

    for i, ax in enumerate(axes):
        if span1_start is not None and span1_end is not None:
            ax.axvspan(span1_start, span1_end + 1, color='red', alpha=0.2, label='Covid-19 Lockdown' if i == 1 else None)
        if span2_start is not None and span2_end is not None:
            ax.axvspan(span2_start, span2_end + 1, color='red', alpha=0.2)
        
    ax1.set_title(f'Patient Count of {category_column} by Year/Month')
    ax1.set_xlabel('Year/Month')
    ax1.set_ylabel('Count')
    ax1.grid(True)
    ax1.get_legend().remove()

    # Stacked bar plot on the right
    percentage_table.T.plot(kind='bar', stacked=True, ax=axes[1], color=custom_colors if custom_colors else None)
    axes[1].set_title(f'Percentage Distribution of {category_column} by Year/Month')
    axes[1].set_xlabel('Year/Month')
    axes[1].set_ylabel('Percentage')
    if len(pivot_table) > 10:
        axes[1].legend(title=category_column, loc='upper right', bbox_to_anchor=(1.6, 1), ncols=2)
    else:
        axes[1].legend(title=category_column, loc='upper right', bbox_to_anchor=(1.46, 1), ncols=1)

    # Adjust layout
    plt.tight_layout()
    plt.show()
    
    # Add total row and column
    pivot_table['Total'] =  pivot_table.sum(axis=1)
    pivot_table.loc['Total'] = pivot_table.sum(axis=0)
    return pivot_table