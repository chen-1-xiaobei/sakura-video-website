# service_status.py
import requests
import time

def check_service_status():
    base_url = "http://localhost:5000"
    endpoints = [
        '/api/health',
        '/vod_list?page=1',
        '/vod_list?page=2&movtype=4'
    ]
    
    print("=== 服务状态检查 ===")
    
    for endpoint in endpoints:
        try:
            start_time = time.time()
            response = requests.get(f"{base_url}{endpoint}", timeout=5)
            end_time = time.time()
            response_time = round((end_time - start_time) * 1000, 2)
            
            if response.status_code == 200:
                print(f"✅ {endpoint}: {response.status_code} ({response_time}ms)")
                try:
                    data = response.json()
                    print(f"   数据: {data.get('code', 'N/A')} - {data.get('message', 'N/A')}")
                except:
                    print(f"   响应不是JSON格式")
            else:
                print(f"❌ {endpoint}: {response.status_code} ({response_time}ms)")
                print(f"   错误: {response.text[:100]}...")
                
        except requests.exceptions.ConnectionError:
            print(f"💥 {endpoint}: 连接被拒绝 - 后端服务可能未运行")
        except requests.exceptions.Timeout:
            print(f"⏰ {endpoint}: 请求超时")
        except Exception as e:
            print(f"🚨 {endpoint}: 未知错误 - {e}")

if __name__ == "__main__":
    check_service_status()