#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   loading.py                                           :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/01 13:54:04 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/22 12:41:36 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


import sys
from importlib.metadata import version


def print_dependencies_helper() -> None:
    print("\n[ERROR] ------------------------------------------------")
    print("If you intend on using python venv, please install the required"
          " dependencies using the following command:")
    print("     python -m venv your_venv_name")
    print("     source your_venv_name/bin/activate")
    print("     pip install -r requirements.txt")
    print()
    print("If you intend on using poetry, please install the required"
          " dependencies using the following command:")
    print("     poetry install --no-root")
    print("     poetry run python loading.py --> "
          "to run the script in poetry venv")


try:
    import pandas as pd  # type: ignore[import-untyped]
except ImportError as e:
    print(f"[ERROR] {e.__class__.__name__}: {e}")
    print_dependencies_helper()
    sys.exit(1)


try:
    import numpy as np  # type: ignore[import-untyped]
except ImportError as e:
    print(f"[ERROR] {e.__class__.__name__}: {e}")
    print_dependencies_helper()
    sys.exit(1)


try:
    import matplotlib.pyplot as plt  # type: ignore[import-untyped]
except ImportError as e:
    print(f"[ERROR] {e.__class__.__name__}: {e}")
    print_dependencies_helper()
    sys.exit(1)


def get_dependencies_info(package_name: str, msg: str) -> None:
    print(f"[OK] {package_name} ({version(package_name)}) - {msg}")


def generate_matrix_data() -> pd.DataFrame:
    data = np.random.rand(100, 10) * 100
    df = pd.DataFrame(data,
                      columns=[f"Matrix {i}" for i in range(1, 11)],
                      index=[f"Day {i}" for i in range(1, 101)])
    return df


def generate_plot(data: list[float]) -> None:
    plt.plot(data, marker="o", linestyle="-")
    plt.title("Matrix Data Distribution")
    plt.grid(True)
    plt.xlabel("Day")
    plt.ylabel("Total by Day")


if __name__ == "__main__":
    print("\nLOADING STATUS: Loading programs...\n")

    print("Checking dependencies:")
    get_dependencies_info("pandas", "Data manipulation ready")
    get_dependencies_info("numpy", "Numerical computing ready")
    get_dependencies_info("matplotlib", "Visualization ready")

    print("\nAnalyzing Matrix data...")
    print("Processing 1000 data points...")

    df = generate_matrix_data()
    df["Total Matrix"] = df.sum(axis=1)

    print("Generating visualization...")
    generate_plot(df["Total Matrix"].tolist())

    print("\nAnalysis complete!")
    plt.savefig("matrix_analysis.png")
    print("Results saved to: matrix_analysis.png")
