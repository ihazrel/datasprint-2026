#Q5
import pandas as pd
dfs = pd.read_csv("C:/Users/User/Downloads/malaysia_house_price_data_2025.csv")

condition = (dfs['Type'] == 'Terrace House')

# newdfs['State'] = dfs.groupby('State')

dfs['Sum'] = dfs.groupby('State')['Transactions'].sum()
dfs['Mean'] = dfs.groupby('State')['Median_PSF'].mean()