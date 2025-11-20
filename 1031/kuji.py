"""
ユーザーに数値を入力
例：5
入力した回数くじを引いた結果を画面に出力
くじは「特賞」「一等」「二等」「はずれ」のどれか
（結果の表示方法はお任せ）
"""
import random

temp=input("数値を入力")
data=["特賞","一等","二等","はずれ"]


for i in range(int(temp)):
    data_choice=random.choice(data)
    print(f"{i+1}回目")
    print(data_choice)
    print("-"*10)

# ----------------------先生解答
# import random

# kuji_list=["特賞","一等","二等","はずれ"]

# num=int(input("何かいくじ引く？"))
# range関数の引数になるので整数化

# for i in range(num):
# 繰り返し文の中でくじをひく

# kekka=random.choice(kuji_list)
# print(f"{i+1}回目)
# print(kekka)
# print("-"*10)
