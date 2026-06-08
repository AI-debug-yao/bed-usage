import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import warnings
warnings.filterwarnings('ignore')

plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'Heiti TC']
plt.rcParams['axes.unicode_minus'] = False

# 读取数据
df = pd.read_excel('hospital_bed_usage_data.xlsx')

print("正在生成可视化图表...\n")

# ==================== 图表1: 各医院病床使用率对比
print("1️⃣ 生成图表1: 各医院病床使用率对比")
hospital_stats = df.groupby(['hospital_name', 'hospital_district']).agg(
    total_beds=('total_beds', 'sum'),
    occupied_beds=('occupied_beds', 'sum')
).reset_index()
hospital_stats['occupancy_rate'] = (hospital_stats['occupied_beds'] / hospital_stats['total_beds'] * 100).round(2)
hospital_stats = hospital_stats.sort_values('occupancy_rate', ascending=False)

fig, ax = plt.subplots(figsize=(14, 10))
colors = {'港岛': '#1f77b4', '九龙': '#ff7f0e', '新界': '#2ca02c'}
bar_colors = [colors[district] for district in hospital_stats['hospital_district']]
bars = ax.barh(hospital_stats['hospital_name'][::-1], hospital_stats['occupancy_rate'][::-1], 
              color=bar_colors[::-1], height=0.7)
for i, bar in enumerate(bars):
    width = bar.get_width()
    ax.text(width + 0.3, bar.get_y() + bar.get_height()/2, 
            f'{width}%', va='center', fontsize=11, fontweight='bold')
ax.set_xlabel('病床使用率 (%)', fontsize=13)
ax.set_title('各医院病床使用率对比', fontsize=16, fontweight='bold', pad=20)
ax.set_xlim(0, 100)
ax.axvline(80, color='red', linestyle='--', alpha=0.7, label='80%警戒线')
ax.legend(fontsize=11)
plt.tight_layout()
plt.savefig('1_hospital_occupancy.png', dpi=200, bbox_inches='tight')
plt.close()

# ==================== 图表2: 各区域病床使用率对比
print("2️⃣ 生成图表2: 各区域病床使用率对比")
district_stats = df.groupby('hospital_district').agg(
    total_beds=('total_beds', 'sum'),
    occupied_beds=('occupied_beds', 'sum')
).reset_index()
district_stats['occupancy_rate'] = (district_stats['occupied_beds'] / district_stats['total_beds'] * 100).round(2)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 7))
# 饼图
colors = ['#ff9999', '#66b3ff', '#99ff99']
ax1.pie(district_stats['total_beds'], labels=district_stats['hospital_district'],
        autopct='%1.1f%%', colors=colors, startangle=90,
        textprops={'fontsize': 12, 'fontweight': 'bold'})
ax1.set_title('各区域病床总量分布', fontsize=14, fontweight='bold', pad=15)
# 柱状图
bars = ax2.bar(district_stats['hospital_district'], district_stats['occupancy_rate'],
               color=colors, width=0.6)
for i, bar in enumerate(bars):
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2., height + 0.5,
            f'{height:.1f}%', ha='center', va='bottom', fontsize=11, fontweight='bold')
ax2.set_ylabel('病床使用率 (%)', fontsize=12)
ax2.set_title('各区域病床使用率对比', fontsize=14, fontweight='bold', pad=15)
ax2.set_ylim(0, 100)
ax2.axhline(80, color='red', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('2_district_comparison.png', dpi=200, bbox_inches='tight')
plt.close()

# ==================== 图表3: 各科室平均使用率
print("3️⃣ 生成图表3: 各科室平均使用率")
dept_overall = df.groupby('department_name').agg(
    total_beds=('total_beds', 'sum'),
    occupied_beds=('occupied_beds', 'sum')
).reset_index()
dept_overall['occupancy_rate'] = (dept_overall['occupied_beds'] / dept_overall['total_beds'] * 100).round(2)
dept_overall = dept_overall.sort_values('occupancy_rate', ascending=False)

fig, ax = plt.subplots(figsize=(14, 10))
colors = plt.cm.viridis(np.linspace(0, 1, len(dept_overall)))
bars = ax.barh(dept_overall['department_name'][::-1], dept_overall['occupancy_rate'][::-1],
              color=colors[::-1], height=0.7)
for i, bar in enumerate(bars):
    width = bar.get_width()
    ax.text(width + 0.3, bar.get_y() + bar.get_height()/2,
            f'{width}%', va='center', fontsize=10)
ax.set_xlabel('病床使用率 (%)', fontsize=13)
ax.set_title('各科室平均病床使用率', fontsize=16, fontweight='bold', pad=20)
ax.set_xlim(0, 100)
ax.axvline(80, color='red', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('3_department_overall.png', dpi=200, bbox_inches='tight')
plt.close()

# ==================== 图表4: 病房特殊状态分布
print("4️⃣ 生成图表4: 病房特殊状态分布")
status_counts = df['special_status'].value_counts()
fig, ax = plt.subplots(figsize=(12, 7))
colors = ['#ff6b6b', '#4ecdc4', '#45b7d1', '#96ceb4', '#ffeaa7']
ax.pie(status_counts.values, labels=status_counts.index, autopct='%1.1f%%',
       colors=colors[:len(status_counts)], startangle=90, textprops={'fontsize': 12})
ax.set_title('病房特殊状态分布', fontsize=16, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig('4_special_status.png', dpi=200, bbox_inches='tight')
plt.close()

# ==================== 图表5: 使用率Top5和Bottom5科室
print("5️⃣ 生成图表5: 使用率Top/Bottom 5科室")
dept_sorted = dept_overall.sort_values('occupancy_rate', ascending=True)
bottom5 = dept_sorted.head()
top5 = dept_sorted.tail()

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
# Top 5
ax1.barh(top5['department_name'], top5['occupancy_rate'],
        color='#2ecc71', height=0.6)
for i, bar in enumerate(ax1.patches):
    width = bar.get_width()
    ax1.text(width + 0.3, bar.get_y() + bar.get_height()/2,
            f'{width}%', va='center', fontsize=11)
ax1.set_title('使用率最高的5个科室', fontsize=14, fontweight='bold', pad=15)
ax1.set_xlim(0, 100)
# Bottom 5
ax2.barh(bottom5['department_name'], bottom5['occupancy_rate'],
        color='#e74c3c', height=0.6)
for i, bar in enumerate(ax2.patches):
    width = bar.get_width()
    ax2.text(width + 0.3, bar.get_y() + bar.get_height()/2,
            f'{width}%', va='center', fontsize=11)
ax2.set_title('使用率最低的5个科室', fontsize=14, fontweight='bold', pad=15)
ax2.set_xlim(0, 100)
plt.tight_layout()
plt.savefig('5_top_bottom_departments.png', dpi=200, bbox_inches='tight')
plt.close()

# ==================== 输出汇总
print("\n" + "="*80)
print("✅ 可视化图表已全部生成完成！")
print("="*80)
print("生成的图表文件：")
print("1. 1_hospital_occupancy.png - 各医院病床使用率对比")
print("2. 2_district_comparison.png - 各区域病床使用率对比")
print("3. 3_department_overall.png - 各科室平均使用率")
print("4. 4_special_status.png - 病房特殊状态分布")
print("5. 5_top_bottom_departments.png - 使用率Top/Bottom 5科室")
print("="*80)

print("\n📊 统计摘要：")
print(f"总记录数: {len(df):,}")
print(f"平均使用率: {df['occupancy_rate'].mean():.2f}%")
print(f"使用率中位数: {df['occupancy_rate'].median():.2f}%")
print(f"使用率范围: {df['occupancy_rate'].min():.2f}% - {df['occupancy_rate'].max():.2f}%")
print(f"\n🏥 医院总数: {df['hospital_name'].nunique()}")
print(f"🏬 科室总数: {df['department_name'].nunique()}")
print(f"🚪 病房总数: {df['ward_name'].nunique()}")
