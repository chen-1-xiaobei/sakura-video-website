# detailed_diagnosis.py
from app.factory import create_app
from flask import request
import datetime

app = create_app()

# 添加请求日志中间件
@app.before_request
def log_request_info():
    print(f"\n=== 请求信息 {datetime.datetime.now()} ===")
    print(f"方法: {request.method}")
    print(f"路径: {request.path}")
    print(f"参数: {request.args.to_dict()}")
    print(f"头部: {{'Authorization': '{request.headers.get('Authorization')}'}}")

@app.after_request
def log_response_info(response):
    print(f"响应状态: {response.status_code}")
    print(f"响应数据大小: {len(response.get_data())} bytes")
    return response

if __name__ == '__main__':
    print("启动带诊断信息的后端服务器...")
    app.run(host='0.0.0.0', port=5000, debug=True)