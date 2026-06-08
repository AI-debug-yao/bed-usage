from flask import Flask, jsonify, render_template
import pandas as pd
from datetime import datetime

app = Flask(__name__)

# 读取数据
df = pd.read_excel('hospital_bed_usage_data.xlsx')
df['timestamp'] = pd.to_datetime(df['timestamp'])

@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/api/kpi')
def get_kpi():
    """获取最新KPI数据"""
    latest_time = df['timestamp'].max()
    latest_data = df[df['timestamp'] == latest_time]
    
    total_beds = latest_data['total_beds'].sum()
    occupied_beds = latest_data['occupied_beds'].sum()
    available_beds = latest_data['available_beds'].sum()
    occupancy_rate = (occupied_beds / total_beds * 100).round(2)
    
    return jsonify({
        'total_beds': int(total_beds),
        'occupied_beds': int(occupied_beds),
        'available_beds': int(available_beds),
        'occupancy_rate': float(occupancy_rate),
        'update_time': latest_time.strftime('%Y-%m-%d %H:%M:%S')
    })

@app.route('/api/hospital-ranking')
def get_hospital_ranking():
    """获取各医院使用率排名"""
    latest_time = df['timestamp'].max()
    latest_data = df[df['timestamp'] == latest_time]
    
    hospital_stats = latest_data.groupby(['hospital_name', 'hospital_district']).agg(
        total_beds=('total_beds', 'sum'),
        occupied_beds=('occupied_beds', 'sum'),
        available_beds=('available_beds', 'sum')
    ).reset_index()
    
    hospital_stats['occupancy_rate'] = (hospital_stats['occupied_beds'] / hospital_stats['total_beds'] * 100).round(2)
    hospital_stats = hospital_stats.sort_values('occupancy_rate', ascending=False)
    
    return jsonify({
        'names': hospital_stats['hospital_name'].tolist(),
        'rates': hospital_stats['occupancy_rate'].tolist(),
        'districts': hospital_stats['hospital_district'].tolist()
    })

@app.route('/api/district-distribution')
def get_district_distribution():
    """获取各区域病床分布"""
    latest_time = df['timestamp'].max()
    latest_data = df[df['timestamp'] == latest_time]
    
    district_stats = latest_data.groupby('hospital_district').agg(
        total_beds=('total_beds', 'sum'),
        occupied_beds=('occupied_beds', 'sum'),
        available_beds=('available_beds', 'sum')
    ).reset_index()
    
    return jsonify({
        'districts': district_stats['hospital_district'].tolist(),
        'total_beds': district_stats['total_beds'].tolist(),
        'occupied_beds': district_stats['occupied_beds'].tolist(),
        'available_beds': district_stats['available_beds'].tolist()
    })

@app.route('/api/department-occupancy')
def get_department_occupancy():
    """获取各科室平均使用率"""
    dept_stats = df.groupby('department_name').agg(
        total_beds=('total_beds', 'sum'),
        occupied_beds=('occupied_beds', 'sum')
    ).reset_index()
    
    dept_stats['occupancy_rate'] = (dept_stats['occupied_beds'] / dept_stats['total_beds'] * 100).round(2)
    dept_stats = dept_stats.sort_values('occupancy_rate', ascending=False)
    
    return jsonify({
        'departments': dept_stats['department_name'].tolist(),
        'rates': dept_stats['occupancy_rate'].tolist()
    })

@app.route('/api/available-beds')
def get_available_beds():
    """获取各医院空闲病床"""
    latest_time = df['timestamp'].max()
    latest_data = df[df['timestamp'] == latest_time]
    
    hospital_available = latest_data.groupby('hospital_name')['available_beds'].sum().sort_values(ascending=False)
    
    return jsonify({
        'hospitals': hospital_available.index.tolist(),
        'available': hospital_available.values.tolist()
    })

@app.route('/api/time-trend')
def get_time_trend():
    """获取时间趋势数据"""
    time_stats = df.groupby(df['timestamp'].dt.date).agg(
        avg_occupancy=('occupancy_rate', 'mean')
    ).reset_index()
    
    time_stats['timestamp'] = time_stats['timestamp'].astype(str)
    
    return jsonify({
        'dates': time_stats['timestamp'].tolist(),
        'rates': time_stats['avg_occupancy'].round(2).tolist()
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8000)
