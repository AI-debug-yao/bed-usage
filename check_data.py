import pandas as pd

df = pd.read_excel('hospital_bed_usage_data.xlsx')

print("数据基本信息：")
print(f"总行数: {len(df):,}")
print(f"\n时间范围: {df['timestamp'].min()} 到 {df['timestamp'].max()}")
print(f"共有 {df['timestamp'].nunique()} 个时间点")

print("\n最新数据时间点:")
latest_time = df['timestamp'].max()
print(latest_time)

print("\n最新数据各医院统计:")
latest_data = df[df['timestamp'] == latest_time]
hospital_stats = latest_data.groupby(['hospital_name', 'hospital_district']).agg(
    total_beds=('total_beds', 'sum'),
    occupied_beds=('occupied_beds', 'sum'),
    available_beds=('available_beds', 'sum')
).reset_index()
hospital_stats['occupancy_rate'] = (hospital_stats['occupied_beds'] / hospital_stats['total_beds'] * 100).round(2)
print(hospital_stats[['hospital_name', 'hospital_district', 'total_beds', 'occupied_beds', 'available_beds', 'occupancy_rate']].to_string(index=False))
