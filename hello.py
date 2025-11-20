import random
# ユーザーに名前を入力してもらい
user_name=input("名前は？")
# こんにちは〇〇さん！と出力してみよう
print("こんにちは",user_name,"さん！",sep="")
# 　　　　"文字列",　変数, "文字列",　sep””は半スぺをなくしているsepはオプション

data=['大吉','中吉','吉','凶','大凶']
data_choice=random.choice(data)


print("今日の運勢は",data_choice,"です！！",sep="")
