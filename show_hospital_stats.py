import pandas as pd

df = pd.read_excel('hospital_bed_usage_data.xlsx')

print("=" * 100)
print("各医院病床使用率统计（完整）")
print("=" * 100)
hospital_stats = df.groupby(['hospital_id', 'hospital_name', 'hospital_district']).agg(
    total_beds=('total_beds', 'sum'),
    occupied_beds=('occupied_beds', 'sum'),
    available_beds=('available_beds', 'sum'),
    avg_occupancy_rate=('occupancy_rate', 'mean')
).reset_index()
hospital_stats['overall_occupancy_rate'] = (hospital_stats['occupied_beds'] / hospital_stats['total_beds'] * 100).round(2)

pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
print(hospital_stats.to_string(index=False))

print("\n" + "=" * 100)
print("按使用率排序（从高到低）")
print("=" * 100)
sorted_stats = hospital_stats.sort_values('overall_occupancy_rate', ascending=False)
print(sorted_stats[['hospital_id', 'hospital_name', 'hospital_district', 'overall_occupancy_rate', 'total_beds', 'occupied_beds', 'available_beds']].to_string(index=False))

print("\n" + "=" * 100)
print("各区域平均使用率")
print("=" * 100)
district_stats = df.groupby('hospital_district').agg(
    total_beds=('total_beds', 'sum'),
    occupied_beds=('occupied_beds', 'sum')
).reset_index()
district_stats['overall_occupancy_rate'] = (district_stats['occupied_beds'] / district_stats['total_beds'] * 100).round(2)
print(district_stats.to_string(index=False))
