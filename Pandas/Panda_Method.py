
import pandas as pd

# ==================================
# 1. PANDAS SERIES
# ==================================

Marks = pd.Series([70, 80, 90, 85, 95])

print("Series:")
print(Marks)


# ==================================
# 2. CREATE A DATAFRAME
# ==================================

Data = {
    "EmpID": [101, 102, 103, 104, 105],
    "Name": ["Rahul", "Amit", "Priya", "Sneha", "John"],
    "Department": ["QA", "Dev", "QA", "Dev", "QA"],
    "Project": ["Banking", "Ecommerce", "Banking", "Retail", "Retail"],
    "Score": [70, 85, 90, 75, 95],
    "TestDate": [
        "2026-12-01",
        "2026-12-02",
        "2026-12-03",
        "2026-12-04",
        "2026-12-05"
    ]
}

df = pd.DataFrame(Data)

print("\nDataFrame:")
print(df)


# ==================================
# 3. SAVE DATA INTO FILES
# ==================================

df.to_csv("employees.csv", index=False)

df.to_excel("employees.xlsx", index=False)

df.to_json("employees.json", orient="records", indent=4)


# ==================================
# 4. LOAD CSV, EXCEL AND JSON
# ==================================

CSV_Data = pd.read_csv("employees.csv")
print("\nCSV Data:")
print(CSV_Data)

Excel_Data = pd.read_excel("employees.xlsx")
print("\nExcel Data:")
print(Excel_Data)

JSON_Data = pd.read_json("employees.json")
print("\nJSON Data:")
print(JSON_Data)


# ==================================
# 5. SELECTING DATA
# ==================================

print("\nSelect One Column:")
print(df["Name"])

print("\nSelect Multiple Columns:")
print(df[["Name", "Score"]])

print("\nSelect Row using loc:")
print(df.loc[0])

print("\nSelect Row using iloc:")
print(df.iloc[1])


# ==================================
# 6. FILTERING DATA
# ==================================

print("\nEmployees with Score above 80:")
print(df[df["Score"] > 80])

print("\nOnly QA Employees:")
print(df[df["Department"] == "QA"])


# ==================================
# 7. SORTING DATA
# ==================================

print("\nSort by Score:")
print(df.sort_values(by="Score"))

print("\nSort by Score Descending:")
print(df.sort_values(by="Score", ascending=False))


# ==================================
# 8. TRANSFORMING DATA
# ==================================

df["Bonus"] = df["Score"] + 5

df["UpdatedScore"] = df["Score"] * 2

print("\nTransformed Data:")
print(df)


# ==================================
# 9. GROUPBY
# ==================================

print("\nGroup by Department:")
print(df.groupby("Department")["Score"].mean())


# ==================================
# 10. AGGREGATION
# ==================================

print("\nAggregation:")
print(
    df.groupby("Department").agg(
        Total_Score=("Score", "sum"),
        Average_Score=("Score", "mean"),
        Highest_Score=("Score", "max"),
        Employee_Count=("EmpID", "count")
    )
)


# ==================================
# 11. PIVOT TABLE
# ==================================

print("\nPivot Table:")
Pivot = df.pivot_table(
    index="Department",
    columns="Project",
    values="Score",
    aggfunc="mean"
)

print(Pivot)


# ==================================
# 12. MERGING DATASETS
# ==================================

Employee_Info = pd.DataFrame({
    "EmpID": [101, 102, 103, 104, 105],
    "City": ["Pune", "Mumbai", "Delhi", "Pune", "Mumbai"]
})

Merged_Data = pd.merge(
    df,
    Employee_Info,
    on="EmpID",
    how="inner"
)

print("\nMerged Data:")
print(Merged_Data)


# ==================================
# 13. HANDLING DATES AND TIMES
# ==================================

df["TestDate"] = pd.to_datetime(df["TestDate"])

print("\nDate Data Type:")
print(df["TestDate"].dtype)

print("\nExtract Year:")
print(df["TestDate"].dt.year)

print("\nExtract Month:")
print(df["TestDate"].dt.month)

print("\nExtract Day:")
print(df["TestDate"].dt.day)

print("\nFilter Dates:")
print(df[df["TestDate"] >= "2026-12-03"])


# ==================================
# 14. BASIC DATA INFORMATION
# ==================================

print("\nFirst 5 Rows:")
print(df.head())

print("\nLast 5 Rows:")
print(df.tail())

print("\nData Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

print("\nCheck Missing Values:")
print(df.isnull().sum())

print("\nCheck Duplicate Rows:")
print(df.duplicated().sum())
