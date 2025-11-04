# check_routes_detailed.py
from app.factory import create_app

app = create_app()

print("=== 详细路由检查 ===")
print(f"应用名称: {app.name}")
print(f"调试模式: {app.debug}")
print(f"路由数量: {len(list(app.url_map.iter_rules()))}")

print("\n=== 所有注册的路由 ===")
for rule in app.url_map.iter_rules():
    methods = ','.join(sorted(rule.methods))
    print(f"{methods:15} {rule.rule:40} -> {rule.endpoint}")

print("\n=== 特别检查 /vod_list 路由 ===")
vod_list_rule = None
for rule in app.url_map.iter_rules():
    if rule.rule == '/vod_list' or rule.rule.endswith('/vod_list'):
        vod_list_rule = rule
        break

if vod_list_rule:
    print(f"✅ 找到 /vod_list 路由:")
    print(f"   端点: {vod_list_rule.endpoint}")
    print(f"   方法: {','.join(sorted(vod_list_rule.methods))}")
else:
    print("❌ 未找到 /vod_list 路由")