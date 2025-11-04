# final_init.py
from app.factory import create_app
from app.extensions import db

app = create_app()

with app.app_context():
    try:
        print("开始创建数据库表...")
        
        # 删除所有现有表
        db.drop_all()
        print("已删除现有表")
        
        # 创建所有表
        db.create_all()
        print("所有数据库表创建成功！")
        
        # 添加一些初始数据
        from app.models.models import MovType, User
        
        # 添加视频类型
        types = ['电影', '电视剧', '动漫', '综艺', '纪录片']
        for type_name in types:
            mov_type = MovType(type_name=type_name)
            db.session.add(mov_type)
        
        # 添加示例用户
        user = User(name='admin')
        user.set_password('admin123')
        db.session.add(user)
        
        db.session.commit()
        print("初始数据添加成功！")
        
        # 验证表创建
        tables = db.engine.table_names()
        print(f"创建的表格: {tables}")
        
    except Exception as e:
        print(f"初始化过程中出错: {e}")
        db.session.rollback()