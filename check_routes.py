# check_routes.py
from app.factory import create_app

app = create_app()

print("=== 已注册的路由 ===")
for rule in app.url_map.iter_rules():
    methods = ','.join(sorted(rule.methods))
    print(f"{rule.endpoint:50} {methods:20} {rule.rule}")

print(f"\n总计: {len(list(app.url_map.iter_rules()))} 个路由")