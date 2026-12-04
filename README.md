# Predicting laptop prices from CPU frequency

HU JIAYI · CISC7204 Assignment 01 · Module 05, Lab 02

I compared polynomial regressions of degrees one through five on the same 119 training laptops and 119 held-out laptops. Each model uses the normalized CPU frequency as its only predictor. This portfolio extract contains the figure and scores from my individual lab notebook, with a standalone script for reproducing that experiment.

[Read the project page](https://rachelhuyx.github.io/cisc7204-assignment-01/)

![Training and test R squared by polynomial degree. Training scores increase throughout. The test score peaks at degree three and falls at degrees four and five.](model-scores.png)

The test R² peaked at 0.157 for degree three. By degree five, training R² had climbed to 0.409 while test R² had fallen to 0.035. The additional flexibility improved the fit within the training sample and gave weaker predictions for the held-out laptops. Choosing a degree after viewing this split also makes its peak score an optimistic estimate of future performance. Repeated cross-validation followed by a separate final test would give a stronger comparison.

## Reproduce the scores

The teaching lab and data were provided by IBM Skills Network. Download the [course dataset](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-Coursera/laptop_pricing_dataset_mod2.csv) and use a Python environment with the packages in requirements.txt.

```sh
python -m pip install -r requirements.txt
python analysis.py laptop_pricing_dataset_mod2.csv
```

Compare the five output rows with [scores.csv](scores.csv). The same 50/50 split and random seed of 1 are used for all models. The script reads only the frequency and price columns. Results are rounded to six decimal places.

Course context: IBM Skills Network, *Model Evaluation and Refinement*, by Abhishek Gagneja and Vicky Kuo. The rendered figure and aggregate scores come from my Assignment 01 submission. I used AI assistance to prepare the portfolio text and standalone reproduction script.
