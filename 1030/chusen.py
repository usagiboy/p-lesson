# 抽選プログラムを作成
# カンマ区切りで名前を複数入力
# （ローマ字にほんごOK）
# 入力された中から１人えらぶ
# 当選者は～さんですと出力
import random

user=input("カンマ区切りで名前を複数入力")
user_li=user.split(",")

date_choice=random.choice(user_li)

print(f"当選者は{date_choice}さんです！")



