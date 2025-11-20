import datetime

after_day=int(input("今日から何日後を調べますか"))

diff=datetime.timedelta(days=after_day)

ans=datetime.date.today()+diff

# print(ans)
week_list=["月","火","水","木","金","土","日"]
week_name=week_list[ans.weekday()]

print(f"今日から{after_day}日は{ans}({week_name})です")