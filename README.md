# 医院病床使用监控大屏

基于 Flask + ECharts 构建的可视化大屏系统

## 功能特性

### 📊 5个核心可视化图表：

1. **顶部KPI指标卡片**
   - 总病床数
   - 已占用病床
   - 空闲病床
   - 平均使用率

2. **各医院病床使用率排名**（左上）
   - 横向柱状图，按使用率降序
   - 不同颜色区分区域（港岛/九龙/新界）

3. **各区域病床分布**（右上）
   - 堆叠柱状图
   - 展示总病床、已占用、空闲的分布

4. **各科室平均使用率**（左下）
   - 横向柱状图
   - 渐变色效果

5. **各医院空闲病床分布**（右下）
   - 环形饼图
   - 直观展示哪家医院空闲病床最多

## 快速启动

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 启动服务

#### 方式A：前台运行（查看日志）
```bash
python3 app.py
```

#### 方式B：后台运行（推荐）
```bash
# 使用便捷脚本（推荐）
./start.sh

# 或手动启动
nohup python3 app.py > app.log 2>&1 &
echo $! > app.pid
```

#### 停止服务
```bash
# 使用便捷脚本（推荐）
./stop.sh

# 或手动停止
kill $(cat app.pid)
```

#### 查看日志
```bash
tail -f app.log
```

### 3. 访问大屏
打开浏览器访问：`http://localhost:8000`

## 项目结构
```
bed_usage/
├── app.py                              # Flask后端应用（主程序）
├── start.sh                            # 启动服务脚本
├── stop.sh                             # 停止服务脚本
├── requirements.txt                    # Python依赖
├── hospital_bed_usage_data.xlsx        # 原始数据
│
├── templates/
│   └── dashboard.html                 # 大屏前端页面
│
├── 分析脚本/
│   ├── view_bed_data.py               # 查看数据结构
│   ├── check_data.py                  # 检查数据时间范围
│   ├── show_hospital_stats.py         # 展示医院统计
│   ├── calculate_occupancy.py         # 计算使用率并导出Excel
│   └── fix_pie_chart.py               # 修复饼图重叠问题
│
├── 可视化脚本/
│   ├── visualize_occupancy.py         # 完整可视化（7图表）
│   └── visualize_simple.py            # 简化版可视化（5图表）
│
├── 生成图表/
│   ├── 1_hospital_occupancy.png       # 各医院使用率对比
│   ├── 1_hospital_occupancy_comparison.png
│   ├── 2_district_comparison.png      # 各区域分布
│   ├── 3_department_overall.png       # 各科室使用率
│   ├── 4_hospital_dept_heatmap.png    # 热力图
│   ├── 4_special_status.png           # 特殊状态饼图
│   ├── 4_special_status_bar.png       # 特殊状态柱状图
│   ├── 4_special_status_fixed.png     # 优化后的饼图
│   └── 5_top_bottom_departments.png   # 科室Top/Bottom
│
├── 导出数据/
│   ├── hospital_occupancy_stats.xlsx  # 各医院统计
│   └── department_occupancy_stats.xlsx # 各科室统计
│
└── README.md                           # 说明文档
```

## API接口

- `GET /` - 首页
- `GET /api/kpi` - 获取KPI指标
- `GET /api/hospital-ranking` - 获取医院排名
- `GET /api/district-distribution` - 获取区域分布
- `GET /api/department-occupancy` - 获取科室使用率
- `GET /api/available-beds` - 获取空闲病床
- `GET /api/time-trend` - 获取时间趋势

## 技术栈

- **后端**: Flask
- **可视化**: ECharts 5.4.3
- **数据处理**: Pandas
- **UI设计**: 深色科技风 + 蓝色渐变

## 当前运行状态

✅ 服务已启动，正在后台运行：
- **访问地址**: http://127.0.0.1:8000
- **局域网地址**: http://192.168.1.102:8000
- **PID**: 60950
- **查看日志**: `tail -f app.log`
- **停止服务**: `./stop.sh`
- **数据时间范围**: 2023-12-01 至 2023-12-30
- **最新数据**: 2023-12-30 20:00:00

## 项目完成度

- [x] 数据探索与分析
- [x] 统计计算与Excel导出
- [x] 5个关键图表可视化（PNG）
- [x] Flask + ECharts大屏
- [x] 文档整理
