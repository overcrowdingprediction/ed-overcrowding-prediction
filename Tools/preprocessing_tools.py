import pandas as pd

def calculate_missing_duplicate_uniqueValues_per_column(df):
    missing_percentages = df.isnull().mean() * 100
    duplicate_percentages = list()
    unique_values = list()
    for column in df.columns:
        try:
            perc_dups_per_column = df.duplicated(subset=[column], keep=False).value_counts(normalize=True).loc[True]
            duplicate_percentages.append(perc_dups_per_column * 100)
        except KeyError:
            duplicate_percentages.append(0)
        unique_values_per_column = df[column].unique()
        unique_values.append(unique_values_per_column[:10])

    missing_value_df = pd.DataFrame({
                                     'Missing %': missing_percentages,
                                     'Duplicate %': duplicate_percentages,
        'Unique values (excerpt)': unique_values
                                    }) #.sort_values('percent_missing', ascending=False)
    return missing_value_df

def percentage_difference(value1, value2, rounding=2):
    """
    Calculate the percentage difference between two values.

    Args:
        value1 (float or int): The first value.
        value2 (float or int): The second value.
        rounding (int, optional): The number of decimal places to round the result to. Default is 2.

    Returns:
        float: The percentage difference between the two values, rounded to the specified number of decimal places.
    """
    difference = abs(value1 - value2)
    average = (value1 + value2) / 2
    percentage_diff = (difference / average) * 100
    return round(percentage_diff, rounding)

def drop_rows_and_print_number_of_rows_dropped(df, cols):
    initial_count = len(df)
    df = df.dropna(subset=cols, how='all')
    final_count = len(df)
    print(f"Number of rows dropped: {initial_count - final_count} on {cols}")
    return df

def drop_certain_values_and_print_number_dropped(df, column_name_string, value_string):
    """
    Drop rows with certain String values in a specified column and print the number of rows dropped.

    Args:
        df (pandas.DataFrame): The DataFrame to process.
        column_name_string (str): The name of the column to check for the string value.
        value_string (str): The String value of rows to be dropped.

    Returns:
        pandas.DataFrame: The DataFrame with specified values removed from the specified column.
    """
    length_before_drop = len(df)
    
    df = df[df[column_name_string] != value_string]
        
    length_after_drop = len(df)
    length_difference_absolute = length_before_drop - length_after_drop
    length_difference_percentage = percentage_difference(length_before_drop, length_after_drop)
    print("{} of {} values dropped ({}%) by filtering out '{}' values in the column: {}".format(
        length_difference_absolute, length_before_drop, length_difference_percentage, value_string, column_name_string))
    return df

def get_date_range(start, end, frequency, delete_last = False):

    if delete_last:
        inclusive = "left"
    else:
        inclusive = "both"
    
    date_range = pd.date_range(start=start,
                               end=end,
                               freq=frequency,
                               inclusive=inclusive)
    return list(date_range)