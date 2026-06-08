#!/bin/bash
# 启动Flask大屏服务

cd "$(dirname "$0")"

echo "🚀 正在启动医院病床使用监控大屏..."

# 检查是否已有进程在运行
if [ -f "app.pid" ]; then
    PID=$(cat app.pid 2>/dev/null)
    if [ -n "$PID" ] && kill -0 $PID 2>/dev/null; then
        echo "⚠️  服务已在运行 (PID: $PID)"
        echo "   访问地址: http://127.0.0.1:8000"
        exit 1
    else
        rm -f app.pid
    fi
fi

# 启动服务
nohup python3 app.py > app.log 2>&1 &
echo $! > app.pid

sleep 2

# 检查启动状态
PID=$(cat app.pid 2>/dev/null)
if kill -0 $PID 2>/dev/null; then
    echo "✅ 服务启动成功！"
    echo "   PID: $PID"
    echo "   访问地址: http://127.0.0.1:8000"
    echo "   查看日志: tail -f app.log"
else
    echo "❌ 服务启动失败，请检查日志:"
    tail -n 20 app.log
    rm -f app.pid
fi
