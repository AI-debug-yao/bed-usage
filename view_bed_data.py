import pandas as pd

df = pd.read_excel('hospital_bed_usage_data.xlsx')

print("=" * 80)
print("字段列表（列名）：")
print("=" * 80)
for i, col in enumerate(df.columns, 1):
    print(f"{i}. {col}")

print("\n" + "=" * 80)
print("数据类型信息：")
print("=" * 80)
print(df.info())

print("\n" + "=" * 80)
print("前20行数据：")
print("=" * 80)
print(df.head(20).to_string())

print("\n" + "=" * 80)
print(f"数据总行数: {len(df)}")
print(f"数据总列数: {len(df.columns)}")
print("=" * 80)
