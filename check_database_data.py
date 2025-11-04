# check_database_data.py
from app.factory import create_app
from app.extensions import db
from app.models.models import MovDetail, MovType

app = create_app()

with app.app_context():
    print("=== 数据库数据检查 ===")
    
    # 检查视频类型表
    print("\n1. 视频类型表 (sakura_movtype):")
    mov_types = MovType.query.all()
    for mt in mov_types:
        print(f"   type_id: {mt.type_id}, type_name: {mt.type_name}")
    
    # 检查视频详情表中的类型分布
    print("\n2. 视频类型分布 (sakura_movdetail):")
    from sqlalchemy import func
    type_stats = db.session.query(
        MovDetail.type_id, 
        MovDetail.type_name,
        func.count(MovDetail.id).label('count')
    ).group_by(MovDetail.type_id, MovDetail.type_name).all()
    
    for stat in type_stats:
        print(f"   type_id: {stat.type_id}, type_name: {stat.type_name}, 数量: {stat.count}")
    
    # 检查 movtype=4 对应的具体类型
    print("\n3. movtype=4 对应的类型检查:")
    target_types = [4, 30, 31, 32, 33, 22]
    for type_id in target_types:
        count = MovDetail.query.filter_by(type_id=type_id).count()
        type_name = db.session.query(MovType.type_name).filter_by(type_id=type_id).scalar()
        print(f"   type_id: {type_id}, type_name: {type_name}, 视频数量: {count}")
    
    # 检查总视频数量
    total_videos = MovDetail.query.count()
    print(f"\n4. 总视频数量: {total_videos}")