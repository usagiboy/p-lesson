import random

kuji_list=["特賞","一等","二等","はずれ"]

num=int(input("何かいくじ引く？"))
# range関数の引数になるので整数化

for i in range(num):
# 繰り返し文の中でくじをひく

    kekka=random.choice(kuji_list)
    print(f"{i+1}回目")
    print(kekka)
    print("-"*10)