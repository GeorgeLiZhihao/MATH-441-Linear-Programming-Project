from operator import le

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from pulp import *

fee_df = pd.read_excel("fee.xlsx", header=None, names=["Food Name", "Price Per Gram"])
# df = pd.read_excel("Nutrition Tables.xlsx")
df = pd.read_excel("Nutrition_Tables_verified.xlsx")

b = (df["Daily Requirement"]).to_numpy()
A_df = df.drop(columns=["Unnamed: 0", "Daily Requirement", "units"])
A = A_df.to_numpy()
c = fee_df["Price Per Gram"].to_numpy()


len_nutrition = A.shape[0]
len_food = A.shape[1]

x = [LpVariable(f"x1_{i}", lowBound=0) for i in range(len_food)]


prob2 = LpProblem("CostMinimizationProblem", LpMaximize)
prob2 += lpSum(A[2, i] * x[i] for i in range(len_food))

budget = 35
prob2 += lpSum(c[i] * x[i] for i in range(len_food)) <= budget


for j in range(len_nutrition):
    prob2 += lpSum(A[j, i] * x[i] for i in range(len_food)) >= b[j]

vegetable_idx = [0, 1, 2, 4]
# fruit_idx = [5, 6, 7, 8, 9]
# grain_idx     = [3]
# meat_idx = [10, 11, 12, 13, 14]
# milk_idx = [15]

# VEG_MIN   = 200;  VEG_MAX   = 600   # vegetable constrain
# FRUIT_MIN = 200;  FRUIT_MAX = 1500  # fruit constrain
# GRAIN_MIN = 100;  GRAIN_MAX = 500   # grain constrain
# MEAT_MIN  = 100;  MEAT_MAX  = 500   # meat constrain
# MILK_MIN  = 200;  MILK_MAX  = 300   # milk constrain


# prob1 += lpSum(x[i] for i in vegetable_idx) >= VEG_MIN,  "Vegetable_Min"
# prob1 += lpSum(x[i] for i in vegetable_idx) <= VEG_MAX,  "Vegetable_Max"
# prob1 += lpSum(x[i] for i in fruit_idx) >= FRUIT_MIN, "Fruit_Min"
# prob1 += lpSum(x[i] for i in fruit_idx) <= FRUIT_MAX, "Fruit_Max"
# prob1 += lpSum(x[i] for i in grain_idx) >= GRAIN_MIN, "Grain_Min"
# prob1 += lpSum(x[i] for i in grain_idx) <= GRAIN_MAX, "Grain_Max"
# prob1 += lpSum(x[i] for i in meat_idx) >= MEAT_MIN, "Meat_Min"
# prob1 += lpSum(x[i] for i in meat_idx) <= MEAT_MAX, "Meat_Max"
# prob1 += lpSum(x[i] for i in milk_idx) >= MILK_MIN, "Milk_Min"
# prob1 += lpSum(x[i] for i in milk_idx) <= MILK_MAX, "Milk_Max"


prob2.solve()


print("Status:", LpStatus[prob2.status])
print("Objective: {:.2f}".format(value(prob2.objective)))

food_names = A_df.keys()
values = [x[i].varValue for i in range(len_food)]
plt.figure(figsize=(12, 7))
bars = plt.bar(food_names, values)
plt.bar_label(bars, fmt="%.1f", padding=3)
plt.xticks(rotation=45, ha="right")
plt.ylabel("Quantity (Grams (g))")
plt.tight_layout()
plt.show()  # use these to visually show the result
