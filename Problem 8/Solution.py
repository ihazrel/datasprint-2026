# Q8
import pandas as pd
dfs = pd.read_csv("C:/Users/User/Downloads/vehicleLoanData.csv")

dfs.dropna(inplace=True)

g_condition = (
    (dfs['Employment_Type'] == 'Government')
    & ((dfs['Education_Level'] == 'Bachelor') | (dfs['Education_Level'] == 'Diploma'))
)

p_condition = (
    (dfs['Employment_Type'] == 'Private')
    & ((dfs['Education_Level'] == 'Bachelor') | (dfs['Education_Level'] == 'Diploma'))
)

gomen = dfs[g_condition]
private = dfs[p_condition]

from scipy.stats import linregress
g_regression_result = linregress(gomen['Loan_Amount'], gomen['Monthly_Installment'])
g_slope = g_regression_result.slope

p_regression_result = linregress(private['Loan_Amount'], private['Monthly_Installment'])
p_slope = p_regression_result.slope

from scipy.stats import pearsonr
g_correlation_value, g_p_value = pearsonr(gomen['Loan_Amount'], gomen['Monthly_Installment'])
p_correlation_value, p_p_value = pearsonr(private['Loan_Amount'], private['Monthly_Installment'])

print(f'Relationship analysis between Loan Amount and Monthly Installment')
print(f'Slope (Government): {g_slope}')
print(f'Slope (Private): {p_slope}')
print(f'Pearson Correlation (Government): {g_correlation_value}')
print(f'Pearson Correlation (Private): {p_correlation_value}')
print(f'Conclusion (Government):')
print(f'1. The relationship type is {'positive' if g_slope >= 0 else 'negative'}.')
print(f'2. The strength of the relationship is {'strong' if g_correlation_value >= 0.7 else 'moderate' if g_correlation_value >= 0.5 else 'weak'}.')
print(f'Conclusion (Private):')
print(f'1. The relationship type is {'positive' if p_slope >= 0 else 'negative'}.')
print(f'2. The strength of the relationship is {'strong' if p_correlation_value >= 0.7 else 'moderate' if p_correlation_value >= 0.5 else 'weak'}.')