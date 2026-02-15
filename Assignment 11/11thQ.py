

import pandas as pd

sal=pd.read_csv("Salaries.csv")

print("Head\n\n",sal.head())

sal.info()

print(pd.to_numeric(sal["BasePay"],errors="coerce").mean())

print(pd.to_numeric(sal["OvertimePay"],errors="coerce").mean())

print(sal[sal["EmployeeName"]=="JOSEPH DRISCOLL"]["JobTitle"])

print(sal[sal["EmployeeName"]=="JOSEPH DRISCOLL"]["TotalPayBenefits"].values[0])

print(sal.loc[sal["TotalPayBenefits"].idxmax(),"EmployeeName"])

print(sal.loc[sal["TotalPayBenefits"].idxmin(),"EmployeeName"])

print(sal["JobTitle"].nunique())

print(sal["JobTitle"].value_counts().head(5))

sal_2013 = sal[sal["Year"] == 2013]

print((sal_2013["JobTitle"].value_counts() == 1).sum())