import pandas as pd
df = pd.read_csv('data/employees.csv')
%timeit df['salary'].mean()
print('Rows:', len(df), '| Mean salary:', df['salary'].mean())
