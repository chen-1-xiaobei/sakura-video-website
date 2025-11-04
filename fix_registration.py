# fix_registration.py
from app.factory import create_app
from app.extensions import db

app = create_app()

with app.app_context():
    try:
        print("检查数据库连接...")
        
        # 测试数据库连接
        result = db.engine.execute("SELECT 1")
        print("数据库连接正常")
        
        # 检查用户表结构
        print("检查用户表结构...")
        result = db.engine.execute("DESCRIBE sakura_user")
        for row in result:
            print(f"字段: {row[0]}, 类型: {row[1]}")
        
        # 修改密码哈希字段长度（如果需要）
        try:
            db.engine.execute("ALTER TABLE sakura_user MODIFY password_hash VARCHAR(255)")
            print("已修改password_hash字段长度为255")
        except Exception as e:
            print(f"修改字段长度可能已存在: {e}")
        
        # 测试插入用户数据
        from app.models.models import User
        
        # 先删除可能存在的测试用户
        test_user = User.query.filter_by(name='testuser').first()
        if test_user:
            db.session.delete(test_user)
            db.session.commit()
            print("已删除现有的测试用户")
        
        # 创建新用户
        user = User(name='testuser')
        user.set_password('testpass')
        db.session.add(user)
        db.session.commit()
        print("测试用户创建成功！")
        
        # 验证密码
        test_user = User.query.filter_by(name='testuser').first()
        if test_user and test_user.validate_password('testpass'):
            print("密码验证成功！")
        else:
            print("密码验证失败！")
            
    except Exception as e:
        print(f"修复过程中出错: {e}")
        import traceback
        traceback.print_exc()