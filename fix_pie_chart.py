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

print("重新生成优化的饼状图...")

# 病房特殊状态分布
status_counts = df['special_status'].value_counts()

fig, ax = plt.subplots(figsize=(14, 10))

# 设置爆炸效果，让小部分分离出来
explode = []
for i, (name, count) in enumerate(status_counts.items()):
    if count / len(df) < 0.05:  # 小于5%的部分分离
        explode.append(0.3)
    elif count / len(df) < 0.1:  # 小于10%的轻微分离
        explode.append(0.15)
    else:
        explode.append(0)

colors = ['#ff6b6b', '#4ecdc4', '#45b7d1', '#96ceb4', '#ffeaa7', '#dfe6e9', '#fd79a8']

# 创建饼图，使用图例代替直接标注
wedges, texts, autotexts = ax.pie(
    status_counts.values,
    explode=explode,
    autopct='%1.1f%%',
    colors=colors[:len(status_counts)],
    startangle=90,
    pctdistance=0.85,
    labeldistance=1.1,
    textprops={'fontsize': 12, 'fontweight': 'bold'}
)

# 添加图例
plt.legend(wedges, status_counts.index,
           title="特殊状态",
           loc="center left",
           bbox_to_anchor=(1, 0, 0.5, 1),
           fontsize=11)

ax.set_title('病房特殊状态分布', fontsize=18, fontweight='bold', pad=30)

# 确保饼图是圆形
plt.axis('equal')

plt.tight_layout()
plt.savefig('4_special_status_fixed.png', dpi=300, bbox_inches='tight')
plt.close()

# 同时创建一个柱状图版本作为补充
fig, ax = plt.subplots(figsize=(12, 7))
bars = ax.bar(status_counts.index, status_counts.values, 
              color=colors[:len(status_counts)], width=0.6)
for i, bar in enumerate(bars):
    height = bar.get_height()
    percentage = (height / len(df) * 100).round(1)
    ax.text(bar.get_x() + bar.get_width()/2., height + len(df)*0.005,
            f'{height:,}\n({percentage}%)', ha='center', va='bottom', fontsize=10)

ax.set_ylabel('病房数量', fontsize=13)
ax.set_title('病房特殊状态分布（柱状图）', fontsize=16, fontweight='bold', pad=20)
ax.grid(True, alpha=0.3, axis='y')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('4_special_status_bar.png', dpi=300, bbox_inches='tight')
plt.close()

print("\n✅ 优化后的饼状图已生成！")
print("生成的文件：")
print("1. 4_special_status_fixed.png - 优化后的饼状图（带图例）")
print("2. 4_special_status_bar.png - 补充的柱状图版本")
print("\n特殊状态统计：")
for status, count in status_counts.items():
    percentage = (count / len(df) * 100).round(2)
    print(f"  {status}: {count:,} ({percentage}%)")
