"""
This file shall be used to download or generate the dataset that will be used in the project

USAGE:
uv run dataset.py linear_regression

probable first argument should be like this:
    k_mean, linear_regression etc
"""

import sys
import csv
import random

if __name__ == '__main__':
    if sys.argv[1].lower() == 'linear_regression':
        with open("dataset/data.csv", 'w', newline='', encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile, delimiter=',')

            writer.writerow(["study_time", "score"])

            for i in range(100):
                writer.writerow([random.randint(0, 24), random.randint(0, 100)])

        print("Generated random data for linear regression")