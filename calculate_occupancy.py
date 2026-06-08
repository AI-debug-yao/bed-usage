import pandas as pd

df = pd.read_excel('hospital_bed_usage_data.xlsx')

print("=" * 80)
print("各医院病床使用率统计")
print("=" * 80)
hospital_stats = df.groupby(['hospital_id', 'hospital_name']).agg(
    total_beds=('total_beds', 'sum'),
    occupied_beds=('occupied_beds', 'sum'),
    available_beds=('available_beds', 'sum'),
    avg_occupancy_rate=('occupancy_rate', 'mean')
).reset_index()
hospital_stats['overall_occupancy_rate'] = (hospital_stats['occupied_beds'] / hospital_stats['total_beds'] * 100).round(2)
print(hospital_stats[['hospital_id', 'hospital_name', 'total_beds', 'occupied_beds', 'available_beds', 'overall_occupancy_rate']].to_string(index=False))

print("\n" + "=" * 80)
print("各科室病床使用率统计")
print("=" * 80)
dept_stats = df.groupby(['hospital_id', 'hospital_name', 'department_id', 'department_name']).agg(
    total_beds=('total_beds', 'sum'),
    occupied_beds=('occupied_beds', 'sum'),
    available_beds=('available_beds', 'sum'),
    avg_occupancy_rate=('occupancy_rate', 'mean')
).reset_index()
dept_stats['overall_occupancy_rate'] = (dept_stats['occupied_beds'] / dept_stats['total_beds'] * 100).round(2)
print(dept_stats[['hospital_id', 'hospital_name', 'department_id', 'department_name', 'total_beds', 'occupied_beds', 'available_beds', 'overall_occupancy_rate']].to_string(index=False))

print("\n" + "=" * 80)
print("各医院及科室病床使用率统计已完成")
print("=" * 80)

hospital_stats.to_excel('hospital_occupancy_stats.xlsx', index=False)
dept_stats.to_excel('department_occupancy_stats.xlsx', index=False)
print("\n结果已保存到:")
print("- hospital_occupancy_stats.xlsx (各医院统计)")
print("- department_occupancy_stats.xlsx (各科室统计)")
