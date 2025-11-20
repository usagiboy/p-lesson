import datetime

temp=input("生年月日をハイフン区切りで入力")
birth=temp.split("-")

y=int(birth[0])
m=int(birth[1])
d=int(birth[2])

# ↓日付型を作ろう（年月日は）整数型じゃないとだめ
birthday=datetime.date(y,m,d)

week=birthday.weekday()
# ↑曜日の数字が入ってる
week_list=["月","火","水","木","金","土","日"]
week_name=week_list[week]
# ↑日本語の曜日に変わった

today=datetime.date.today()
diff=today-birthday
diff=diff.days

# f文字列使用例↓コーテーション前の「ｆ」がポイント
print(f"あなたは{y}年{m}月{d}日{week_name}曜日生まれですね。今日まで{diff}日生きている。")




