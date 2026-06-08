import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
import seaborn as sns
import numpy as np
from matplotlib import font_manager
import warnings
warnings.filterwarnings('ignore')

# 设置中文字体（使用系统中可用的中文字体
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'SimHei', 'WenQuanYi Micro Hei', 'Heiti TC']
plt.rcParams['axes.unicode_minus'] = False

# 读取数据
df = pd.read_excel('hospital_bed_usage_data.xlsx')

print("正在生成可视化图表...")

# ==================== 图表1: 各医院病床使用率对比（横向柱状图）
print("生成图表1: 各医院病床使用率对比")
hospital_stats = df.groupby(['hospital_id', 'hospital_name', 'hospital_district']).agg(
    total_beds=('total_beds', 'sum'),
    occupied_beds=('occupied_beds', 'sum')
).reset_index()
hospital_stats['occupancy_rate'] = (hospital_stats['occupied_beds'] / hospital_stats['total_beds'] * 100).round(2)
hospital_stats = hospital_stats.sort_values('occupancy_rate', ascending=True)

fig, ax = plt.subplots(figsize=(14, 10))
colors = {'港岛': '#1f77b4', '九龙': '#ff7f0e', '新界': '#2ca02c'}
bar_colors = [colors[district] for district in hospital_stats['hospital_district']]

bars = ax.barh(hospital_stats['hospital_name'], hospital_stats['occupancy_rate'], color=bar_colors, height=0.7)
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
plt.savefig('1_hospital_occupancy_comparison.png', dpi=300, bbox_inches='tight')
plt.close()

# ==================== 图表2: 各区域病床使用率对比（饼图+柱状图）
print("生成图表2: 各区域病床使用率对比")
district_stats = df.groupby('hospital_district').agg(
    total_beds=('total_beds', 'sum'),
    occupied_beds=('occupied_beds', 'sum')
).reset_index()
district_stats['occupancy_rate'] = (district_stats['occupied_beds'] / district_stats['total_beds'] * 100).round(2)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 7))

# 饼图
colors = ['#ff9999', '#66b3ff', '#99ff99']
wedges, texts, autotexts = ax1.pie(
    district_stats['total_beds'],
    labels=district_stats['hospital_district'],
    autopct='%1.1f%%',
    colors=colors,
    startangle=90,
    textprops={'fontsize': 12, 'fontweight': 'bold'}
)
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
plt.savefig('2_district_comparison.png', dpi=300, bbox_inches='tight')
plt.close()

# ==================== 图表3: 各科室平均使用率（横向条形图）
print("生成图表3: 各科室平均使用率")
dept_overall = df.groupby('department_name').agg(
    total_beds=('total_beds', 'sum'),
    occupied_beds=('occupied_beds', 'sum')
).reset_index()
dept_overall['occupancy_rate'] = (dept_overall['occupied_beds'] / dept_overall['total_beds'] * 100).round(2)
dept_overall = dept_overall.sort_values('occupancy_rate', ascending=True)

fig, ax = plt.subplots(figsize=(14, 10))
colors = plt.cm.viridis(np.linspace(0, 1, len(dept_overall)))
bars = ax.barh(dept_overall['department_name'], dept_overall['occupancy_rate'], color=colors, height=0.7)
for i, bar in enumerate(bars):
    width = bar.get_width()
    ax.text(width + 0.3, bar.get_y() + bar.get_height()/2,
             f'{width}%', va='center', fontsize=10)
ax.set_xlabel('病床使用率 (%)', fontsize=13)
ax.set_title('各科室平均病床使用率', fontsize=16, fontweight='bold', pad=20)
ax.set_xlim(0, 100)
ax.axvline(80, color='red', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('3_department_overall.png', dpi=300, bbox_inches='tight')
plt.close()

# ==================== 图表4: 各医院内部科室使用率热力图
print("生成图表4: 各医院科室使用率热力图")
hospital_dept = df.groupby(['hospital_name', 'department_name']).agg(
    occupancy_rate=('occupancy_rate', 'mean')
).reset_index()
pivot_data = hospital_dept.pivot(index='hospital_name', columns='department_name', values='occupancy_rate')

fig, ax = plt.subplots(figsize=(16, 12))
sns.heatmap(pivot_data, annot=True, fmt='.1f', cmap='RdYlGn_r', 
             cbar_kws={'label': '使用率 (%)'}, ax=ax,
             annot_kws={'size': 9})
ax.set_title('各医院科室病床使用率热力图', fontsize=16, fontweight='bold', pad=20)
ax.set_xlabel('科室', fontsize=12)
ax.set_ylabel('医院', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('4_hospital_dept_heatmap.png', dpi=300, bbox_inches='tight')
plt.close()

# ==================== 图表5: 病床使用率分布直方图
print("生成图表5: 病床使用率分布")
fig, ax = plt.subplots(figsize=(12, 7))
# 直接使用matplotlib的hist，不指定太多参数
n, bins, patches = ax.hist(df['occupancy_rate'].dropna(), color='#1f77b4', 
                          edgecolor='black', alpha=0.7)
ax.set_xlabel('病床使用率 (%)', fontsize=13)
ax.set_ylabel('病房数量', fontsize=13)
ax.set_title('病床使用率分布', fontsize=16, fontweight='bold', pad=20)
ax.axvline(df['occupancy_rate'].mean(), color='red', linestyle='--', 
           label=f'平均: {df["occupancy_rate"].mean():.1f}%')
ax.axvline(80, color='orange', linestyle='--', label='80%')
ax.legend(fontsize=11)
ax.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('5_occupancy_distribution.png', dpi=300, bbox_inches='tight')
plt.close()

# ==================== 图表6: 特殊状态分布
print("生成图表6: 病房特殊状态分布")
status_counts = df['special_status'].value_counts()

fig, ax = plt.subplots(figsize=(12, 7))
colors = ['#ff6b6b', '#4ecdc4', '#45b7d1', '#96ceb4', '#ffeaa7']
wedges, texts, autotexts = ax.pie(
    status_counts.values,
    labels=status_counts.index,
    autopct='%1.1f%%',
    colors=colors,
    startangle=90,
    textprops={'fontsize': 12}
)
ax.set_title('病房特殊状态分布', fontsize=16, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig('6_special_status.png', dpi=300, bbox_inches='tight')
plt.close()

# ==================== 图表7: 时间趋势图
print("生成图表7: 病床使用率时间趋势")
df['date'] = df['timestamp'].dt.date
time_trend = df.groupby('date').agg(
    avg_occupancy=('occupancy_rate', 'mean')
).reset_index()

fig, ax = plt.subplots(figsize=(16, 7))
ax.plot(time_trend['date'], time_trend['avg_occupancy'], marker='o', linewidth=2, markersize=6)
ax.set_xlabel('日期', fontsize=13)
ax.set_ylabel('平均病床使用率 (%)', fontsize=13)
ax.set_title('病床使用率时间趋势', fontsize=16, fontweight='bold', pad=20)
ax.grid(True, alpha=0.3)
ax.axhline(80, color='red', linestyle='--', alpha=0.7)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('7_time_trend.png', dpi=300, bbox_inches='tight')
plt.close()

# ==================== 输出汇总图表
print("\n" + "="*80)
print("可视化图表已生成完成！")
print("="*80)
print("生成的图表文件：")
print("1. 1_hospital_occupancy_comparison.png - 各医院病床使用率对比")
print("2. 2_district_comparison.png - 各区域病床使用率对比")
print("3. 3_department_overall.png - 各科室平均使用率")
print("4. 4_hospital_dept_heatmap.png - 各医院科室使用率热力图")
print("5. 5_occupancy_distribution.png - 病床使用率分布")
print("6. 6_special_status.png - 病房特殊状态分布")
print("7. 7_time_trend.png - 病床使用率时间趋势")
print("="*80)

# 显示统计摘要
print("\n统计摘要：")
print(f"总记录数: {len(df):,}")
print(f"平均使用率: {df['occupancy_rate'].mean():.2f}%")
print(f"使用率中位数: {df['occupancy_rate'].median():.2f}%")
print(f"使用率范围: {df['occupancy_rate'].min():.2f}% - {df['occupancy_rate'].max():.2f}%")
