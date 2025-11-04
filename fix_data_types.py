# fix_data_types.py
from app.factory import create_app
from app.extensions import db
from app.models.models import MovDetail
import datetime

app = create_app()

with app.app_context():
    try:
        print("=== 修复视频数据类型 ===")
        
        # 统计修复前的数据
        print("1. 修复前数据统计:")
        from sqlalchemy import func
        before_stats = db.session.query(
            MovDetail.type_id, 
            MovDetail.type_name,
            func.count(MovDetail.id).label('count')
        ).group_by(MovDetail.type_id, MovDetail.type_name).all()
        
        for stat in before_stats:
            print(f"   类型ID: {stat.type_id}, 类型名: {stat.type_name}, 数量: {stat.count}")
        
        # 修复类型分配错误
        print("2. 修复类型分配...")
        
        # 动漫应该对应 type_id=3, type_name='动漫'
        # 综艺应该对应 type_id=4, type_name='综艺'
        
        # 查找所有类型ID错误的记录
        anime_wrong = MovDetail.query.filter_by(type_id=4, type_name='动漫').all()
        show_wrong = MovDetail.query.filter_by(type_id=3, type_name='综艺').all()
        
        print(f"   找到 {len(anime_wrong)} 条动漫数据被错误标记为综艺")
        print(f"   找到 {len(show_wrong)} 条综艺数据被错误标记为动漫")
        
        # 修复动漫数据 (应该为 type_id=3, type_name='动漫')
        for video in anime_wrong:
            video.type_id = 3
            video.type_name = '动漫'
        
        # 修复综艺数据 (应该为 type_id=4, type_name='综艺')
        for video in show_wrong:
            video.type_id = 4
            video.type_name = '综艺'
        
        db.session.commit()
        print("   ✅ 类型分配修复完成")
        
        # 验证修复结果
        print("3. 修复后数据统计:")
        after_stats = db.session.query(
            MovDetail.type_id, 
            MovDetail.type_name,
            func.count(MovDetail.id).label('count')
        ).group_by(MovDetail.type_id, MovDetail.type_name).all()
        
        for stat in after_stats:
            print(f"   类型ID: {stat.type_id}, 类型名: {stat.type_name}, 数量: {stat.count}")
        
        # 测试API响应
        print("4. 测试API响应...")
        from flask import request
        from app.blueprints.sakura_vod_info import get_vod_list
        
        # 测试动漫类型
        print("   测试动漫类型 (movtype=3):")
        with app.test_request_context('/vod_list?page=1&movtype=3'):
            response = get_vod_list()
            data = response.get_json()
            print(f"     返回 {len(data.get('data', []))} 条动漫数据")
        
        # 测试综艺类型  
        print("   测试综艺类型 (movtype=4):")
        with app.test_request_context('/vod_list?page=1&movtype=4'):
            response = get_vod_list()
            data = response.get_json()
            print(f"     返回 {len(data.get('data', []))} 条综艺数据")
        
        print("🎉 数据类型修复完成！")
        
    except Exception as e:
        print(f"❌ 修复数据类型失败: {e}")
        import traceback
        traceback.print_exc()
        db.session.rollback()