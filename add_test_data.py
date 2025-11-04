# add_test_data.py
from app.factory import create_app
from app.extensions import db
from app.models.models import MovDetail, MovType, User
import datetime
import random

app = create_app()

with app.app_context():
    try:
        print("=== 开始添加测试数据 ===")
        
        # 1. 添加视频类型
        print("1. 添加视频类型...")
        types = [
            (1, '电影'),
            (2, '电视剧'), 
            (3, '动漫'),
            (4, '综艺'),
            (5, '纪录片')
        ]
        
        for type_id, type_name in types:
            if not MovType.query.filter_by(type_id=type_id).first():
                mov_type = MovType(type_id=type_id, type_name=type_name)
                db.session.add(mov_type)
                print(f"   ✅ 添加类型: {type_name} (ID: {type_id})")
        
        db.session.commit()
        
        # 2. 添加测试视频数据
        print("2. 添加测试视频数据...")
        test_videos = []
        
        # 视频标题样本
        movie_titles = [
            "星际穿越", "盗梦空间", "阿凡达", "泰坦尼克号", "肖申克的救赎",
            "这个杀手不太冷", "霸王别姬", "教父", "辛德勒的名单", "美丽人生"
        ]
        
        tv_titles = [
            "权力的游戏", "绝命毒师", "老友记", "生活大爆炸", "纸牌屋",
            "黑镜", "怪奇物语", "西部世界", "切尔诺贝利", "王冠"
        ]
        
        anime_titles = [
            "千与千寻", "你的名字", "进击的巨人", "鬼灭之刃", "海贼王",
            "火影忍者", "龙珠", "名侦探柯南", "钢之炼金术师", "死亡笔记"
        ]
        
        show_titles = [
            "奔跑吧兄弟", "极限挑战", "中国好声音", "歌手", "奇葩说",
            "向往的生活", "明星大侦探", "快乐大本营", "天天向上", "非诚勿扰"
        ]
        
        doc_titles = [
            "地球脉动", "蓝色星球", "人类星球", "宇宙时空之旅", "舌尖上的中国",
            "我在故宫修文物", "航拍中国", "王朝", "我们的星球", "七个世界一个星球"
        ]
        
        all_titles = movie_titles + tv_titles + anime_titles + show_titles + doc_titles
        
        areas = ["中国", "美国", "日本", "韩国", "英国", "法国", "德国"]
        years = ["2023", "2022", "2021", "2020", "2019", "2018"]
        
        for i in range(1, 101):  # 添加100个测试视频
            type_id = (i % 5) + 1
            type_names = {1: '电影', 2: '电视剧', 3: '动漫', 4: '综艺', 5: '纪录片'}
            type_name = type_names[type_id]
            
            # 根据类型选择标题
            if type_id == 1:
                title = movie_titles[i % len(movie_titles)] + f" {i}"
            elif type_id == 2:
                title = tv_titles[i % len(tv_titles)] + f" 第{i}季"
            elif type_id == 3:
                title = anime_titles[i % len(anime_titles)] + f" 第{i}季"
            elif type_id == 4:
                title = show_titles[i % len(show_titles)] + f" 第{i}期"
            else:
                title = doc_titles[i % len(doc_titles)] + f" 第{i}集"
            
            video = MovDetail(
                id=i,
                type_id=type_id,
                type_name=type_name,
                vod_id=1000 + i,  # 避免与可能的现有ID冲突
                vod_name=title,
                vod_pic=f'/static/imgs/{i % 10 + 1}.jpg',
                vod_remarks=f'更新至第{i}集' if type_id in [2, 3] else 'HD',
                vod_time=datetime.datetime.utcnow() - datetime.timedelta(days=random.randint(0, 365)),
                vod_content=f'这是《{title}》的详细描述。这是一部非常精彩的作品，值得观看。',
                vod_actor='测试演员1, 测试演员2, 测试演员3',
                vod_director='测试导演',
                vod_area=random.choice(areas),
                vod_year=random.choice(years),
                vod_score=str(round(random.uniform(7.0, 9.5), 1)),
                vod_douban_score=str(round(random.uniform(7.0, 9.5), 1)),
                vod_play_url=f"第1集$https://example.com/video{i}_1.mp4#第2集$https://example.com/video{i}_2.mp4"
            )
            test_videos.append(video)
        
        db.session.add_all(test_videos)
        db.session.commit()
        print(f"   ✅ 成功添加 {len(test_videos)} 条测试视频数据")
        
        # 3. 添加测试用户
        print("3. 添加测试用户...")
        test_user = User.query.filter_by(name='testuser').first()
        if not test_user:
            user = User(name='testuser')
            user.set_password('testpass')
            db.session.add(user)
            db.session.commit()
            print("   ✅ 添加测试用户: testuser / testpass")
        else:
            print("   ℹ️  测试用户已存在")
        
        # 4. 验证数据添加
        print("4. 验证数据...")
        video_count = MovDetail.query.count()
        user_count = User.query.count()
        type_count = MovType.query.count()
        
        print(f"   📊 数据库统计:")
        print(f"     视频数量: {video_count}")
        print(f"     用户数量: {user_count}") 
        print(f"     类型数量: {type_count}")
        
        # 检查各类型视频分布
        from sqlalchemy import func
        type_stats = db.session.query(
            MovDetail.type_id, 
            MovDetail.type_name,
            func.count(MovDetail.id).label('count')
        ).group_by(MovDetail.type_id, MovDetail.type_name).all()
        
        print(f"   📈 类型分布:")
        for stat in type_stats:
            print(f"     {stat.type_name}: {stat.count} 条")
            
        print("🎉 测试数据添加完成！")
        
    except Exception as e:
        print(f"❌ 添加测试数据失败: {e}")
        import traceback
        traceback.print_exc()
        db.session.rollback()