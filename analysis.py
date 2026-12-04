"""Repeat the Assignment 01 laptop price experiment and print its score table."""
import argparse
import csv
import sys

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", help="Path to the IBM laptop_pricing_dataset_mod2.csv file")
    frame = pd.read_csv(parser.parse_args().csv, usecols=["CPU_frequency", "Price"])
    x_train, x_test, y_train, y_test = train_test_split(
        frame[["CPU_frequency"]], frame["Price"], test_size=0.5, random_state=1
    )
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(["degree", "training_r2", "test_r2"])
    for degree in range(1, 6):
        model = make_pipeline(
            PolynomialFeatures(degree=degree, include_bias=False), LinearRegression()
        )
        model.fit(x_train, y_train)
        table.writerow([
            degree,
            f"{model.score(x_train, y_train):.6f}",
            f"{model.score(x_test, y_test):.6f}",
        ])


if __name__ == "__main__":
    main()
