#!/bin/bash
# 停止Flask大屏服务

cd "$(dirname "$0")"

echo "🛑 正在停止医院病床使用监控大屏..."

# 从PID文件获取进程ID
if [ -f "app.pid" ]; then
    PID=$(cat app.pid 2>/dev/null)
    if [ -n "$PID" ]; then
        if kill -0 $PID 2>/dev/null; then
            kill $PID
            echo "✅ 已停止服务 (PID: $PID)"
        else
            echo "⚠️  进程不存在"
        fi
    fi
    rm -f app.pid
else
    # 查找运行中的进程
    PID=$(pgrep -f "python3 app.py" 2>/dev/null)
    if [ -n "$PID" ]; then
        kill $PID
        echo "✅ 已停止服务 (PID: $PID)"
    else
        echo "⚠️  未找到运行中的服务"
    fi
fi
