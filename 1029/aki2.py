import datetime

temp=input("あなたの生年月日をハイフン区切りで入力してください。")
birth=temp.split("-")

y=int(birth[0])
m=int(birth[1])
d=int(birth[2])

birthday=datetime.date(y,m,d)
week=birthday.weekday()
week_list=["月","火","水","木","金","土","日"]
week_name=week_list[week]

today=datetime.date.today()
diff=today-birthday
diff=diff.days


print(f"あなたは{y}年{m}月{d}日{week_name}曜日生まれですね。今日まで{diff}日生きています。")