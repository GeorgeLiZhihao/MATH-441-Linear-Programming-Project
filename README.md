# MATH-441-Linear-Programming-Project

# Diet Optimization using Linear Programming

This project studies a classical **diet optimization problem** using linear programming techniques.  
The objective is to determine optimal quantities of foods that satisfy daily nutritional requirements while optimizing different goals such as cost, protein intake, or calorie intake.

The models are implemented in **Python** using the **PuLP** optimization library.

## Models

Three optimization models are developed:

### 1. Cost Minimization Model
Minimize the total cost of food purchases while ensuring all nutritional requirements are satisfied.

### 2. Protein Maximization Model
Maximize total protein intake under nutritional constraints and a fixed daily budget.

### 3. Calorie Minimization Model
Minimize total calorie intake while still meeting essential nutrient requirements and staying within the budget.

## Data
The model uses:

- Food price data collected from Save-On-Foods (Westbrook Village)
- Nutritional composition data
- Daily nutrient requirements based on Health Canada DRI guidelines

## Methodology
The diet problem is formulated as a **linear programming model**:

- Decision variables represent food quantities (grams per day)
- Constraints enforce minimum nutrient requirements
- Objective functions vary depending on the model

The optimization problems are solved using the **PuLP solver**, and results are visualized using **Matplotlib**.

## Tools
- Python
- PuLP
- NumPy
- Pandas
- Matplotlib
