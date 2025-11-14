import pandas as pd

def group_aggregate_to_excel(
    input_path: str,
    output_path: str,
    group_cols: list,
    agg_cols: list
):
    df = pd.read_excel(input_path)

    agg_dict = {col: ['mean', 'min'] for col in agg_cols}

    result = df.groupby(group_cols).agg(agg_dict)

    result.columns = [f"{col}_{stat}" for col, stat in result.columns]

    result = result.reset_index()

    result.to_excel(output_path, index=False)

    return result

