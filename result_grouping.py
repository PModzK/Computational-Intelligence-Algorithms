import pandas as pd

def group_aggregate_to_excel(
    input_path: str,
    output_path: str,
    group_cols: list,
    agg_cols: list,
    x : int
):
    # Wczytywanie danych
    df = pd.read_excel(input_path)

    if x > 1:
        first_col = agg_cols[0]

        df["_block"] = df.index // x

        # wybór wiersza z minimum w obrębie bloku
        df_reduced = df.loc[
            df.groupby("_block")[first_col].idxmin()
        ].copy()

        # usunięcie kolumny pomocniczej
        df_reduced = df_reduced.drop(columns=["_block"])

        # podmiana danych wejściowych na zredukowane
        df = df_reduced

    agg_dict = {col: ['mean', 'min'] for col in agg_cols}

    result = df.groupby(group_cols).agg(agg_dict)

    result.columns = [f"{col}_{stat}" for col, stat in result.columns]

    result = result.reset_index()

    result.to_excel(output_path, index=False)

    return result

group_aggregate_to_excel("results/results_IHC_76.xlsx", "results/grouped/grouped_IHC_76.xlsx", ["Number of iterations", "Iteration type", "Neighborhood structure"], ["Result", "Time"])
group_aggregate_to_excel("results/results_IHC_127.xlsx", "results/grouped/grouped_IHC_127.xlsx", ["Number of iterations", "Iteration type", "Neighborhood structure"], ["Result", "Time"])
group_aggregate_to_excel("results/results_IHC_50_20.xlsx", "results/grouped/grouped_IHC_50_20.xlsx", ["Number of iterations", "Iteration type", "Neighborhood structure"], ["Result", "Time"])
group_aggregate_to_excel("results/results_IHC_100_10.xlsx", "results/grouped/grouped_IHC_100_10.xlsx", ["Number of iterations", "Iteration type", "Neighborhood structure"], ["Result", "Time"])
group_aggregate_to_excel("results/results_IHC_200_10.xlsx", "results/grouped/grouped_IHC_200_10.xlsx", ["Number of iterations", "Iteration type", "Neighborhood structure"], ["Result", "Time"])