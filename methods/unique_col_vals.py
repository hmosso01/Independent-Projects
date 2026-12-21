"""Quick DataFrame inspection helper. Needs numpy and pandas for the DataFrame you pass in."""

import numpy as np

try:
    from IPython.display import display
except ImportError: # If running outside a notebook
    display = print

separator = "-" * 40


def df_inspection(df, columns=None, max_show=15):
    """
    Print an overview of a DataFrame, then the unique values of each column.

    Parameters
    ----------
    df : pandas.DataFrame
    columns : list of str, optional
        Columns to list unique values for (default: all columns).
    max_show : int
        Most unique values to display per column. The true count is always printed.

    Returns
    -------
    dict
        {column name: numpy array of its unique values}
    """
    columns = list(df.columns) if columns is None else list(columns)

    print("Dataframe head:")
    display(df.head())
    print("Dataframe shape:")
    print(f"Shape: {df.shape}")
    print(separator)
    print("Dataframe dtypes:")
    display(df.dtypes.to_frame("dtype").join(df.isna().sum().rename("nulls")))

    uniques = {}
    last = len(columns) - 1

    for i, col in enumerate(columns):
        values = df[col].unique()

        if not isinstance(values, np.ndarray):       # category, string, nullable types
            values = values.to_numpy()

        if np.issubdtype(values.dtype, np.number):   # sort numbers ascending (NaN goes last)
            values = np.sort(values)

        uniques[col] = values

        print(f"'{col}' [{len(values)} unique values]")
        print(values[:max_show])
        if len(values) > max_show:
            print(f"... showing {max_show} of {len(values)}")

        if i < last:
            print(separator)

    return uniques