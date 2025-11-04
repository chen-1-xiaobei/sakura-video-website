# create_correct_test_data.py
from app.factory import create_app
from app.extensions import db
from app.models.models import MovDetail, MovType, User
import datetime
import random

app = create_app()

def create_correct_test_data():
    with app.app_context():
        try:
            print("=== 创建正确分配的测试数据 ===")
            
            # 清空现有数据（可选）
            # MovDetail.query.delete()
            # db.session.commit()
            # print("已清空现有数据")
            
            # 检查是否已有足够数据
            existing_count = MovDetail.query.count()
            if existing_count >= 50:
                print(f"数据库中已有 {existing_count} 条数据，跳过添加")
                return
            
            print("1. 确保视频类型存在...")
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
                    print(f"   ✅ 添加类型: {type_name}")
            
            db.session.commit()
            
            print("2. 添加正确分类的测试视频数据...")
            
            # 为每种类型创建专门的标题列表
            type_titles = {
                1: [  # 电影
                    "星际穿越", "盗梦空间", "阿凡达", "泰坦尼克号", "肖申克的救赎",
                    "这个杀手不太冷", "霸王别姬", "教父", "辛德勒的名单", "美丽人生",
                    "楚门的世界", "海上钢琴师", "乱世佳人", "罗马假日", "音乐之声"
                ],
                2: [  # 电视剧
                    "权力的游戏", "绝命毒师", "老友记", "生活大爆炸", "纸牌屋",
                    "黑镜", "怪奇物语", "西部世界", "切尔诺贝利", "王冠",
                    "琅琊榜", "庆余年", "长安十二时辰", "隐秘的角落", "白夜追凶"
                ],
                3: [  # 动漫
                    "千与千寻", "你的名字", "进击的巨人", "鬼灭之刃", "海贼王",
                    "火影忍者", "龙珠", "名侦探柯南", "钢之炼金术师", "死亡笔记",
                    "咒术回战", "间谍过家家", "电锯人", "孤独摇滚", "蓝色监狱"
                ],
                4: [  # 综艺
                    "奔跑吧兄弟", "极限挑战", "中国好声音", "歌手", "奇葩说",
                    "向往的生活", "明星大侦探", "快乐大本营", "天天向上", "非诚勿扰",
                    "这！就是街舞", "中国新说唱", "创造营", "青春有你", "王牌对王牌"
                ],
                5: [  # 纪录片
                    "地球脉动", "蓝色星球", "人类星球", "宇宙时空之旅", "舌尖上的中国",
                    "我在故宫修文物", "航拍中国", "王朝", "我们的星球", "七个世界一个星球",
                    "人生七年", "医疗内幕", "食品公司", "监守自盗", "难以忽视的真相"
                ]
            }
            
            areas = ["中国", "美国", "日本", "韩国", "英国", "法国", "德国"]
            years = ["2023", "2022", "2021", "2020", "2019", "2018"]
            
            video_id_start = MovDetail.query.order_by(MovDetail.id.desc()).first()
            video_id_start = video_id_start.id + 1 if video_id_start else 1
            
            test_videos = []
            videos_per_type = 20  # 每种类型创建20个视频
            
            for type_id in range(1, 6):
                type_name = dict(types)[type_id]
                titles = type_titles[type_id]
                
                for i in range(videos_per_type):
                    video_num = (type_id - 1) * videos_per_type + i + 1
                    title_index = i % len(titles)
                    
                    video = MovDetail(
                        id=video_id_start + video_num - 1,
                        type_id=type_id,
                        type_name=type_name,
                        vod_id=2000 + video_num,  # 新的vod_id范围
                        vod_name=f"{titles[title_index]} {video_num}",
                        vod_pic=f'/static/imgs/{(video_num % 10) + 1}.jpg',
                        vod_remarks=f'更新至第{video_num}集' if type_id in [2, 3] else 'HD',
                        vod_time=datetime.datetime.utcnow() - datetime.timedelta(days=random.randint(0, 365)),
                        vod_content=f'这是《{titles[title_index]}》的详细描述。这是一部非常精彩的{type_name}作品，值得观看。',
                        vod_actor='测试演员1, 测试演员2, 测试演员3',
                        vod_director='测试导演',
                        vod_area=random.choice(areas),
                        vod_year=random.choice(years),
                        vod_score=str(round(random.uniform(7.0, 9.5), 1)),
                        vod_douban_score=str(round(random.uniform(7.0, 9.5), 1)),
                        vod_play_url=f"第1集$https://example.com/video{video_num}_1.mp4#第2集$https://example.com/video{video_num}_2.mp4"
                    )
                    test_videos.append(video)
            
            db.session.add_all(test_videos)
            db.session.commit()
            print(f"   ✅ 成功添加 {len(test_videos)} 条正确分类的测试视频数据")
            
            # 验证数据
            print("3. 验证数据分布...")
            from sqlalchemy import func
            type_stats = db.session.query(
                MovDetail.type_id, 
                MovDetail.type_name,
                func.count(MovDetail.id).label('count')
            ).group_by(MovDetail.type_id, MovDetail.type_name).all()
            
            print("   数据分布统计:")
            for stat in type_stats:
                print(f"     {stat.type_name} (ID:{stat.type_id}): {stat.count} 条")
            
            print("🎉 正确分配的测试数据创建完成！")
            
        except Exception as e:
            print(f"❌ 创建测试数据失败: {e}")
            import traceback
            traceback.print_exc()
            db.session.rollback()

if __name__ == "__main__":
    create_correct_test_data()