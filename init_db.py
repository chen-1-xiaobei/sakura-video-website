from app.factory import create_app
from app.extensions import db

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()
    print("所有数据库表创建成功！")