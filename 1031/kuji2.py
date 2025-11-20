"""
100回くじを引き、結果を画面に出力
くじは特賞、一等、二等、はずれのどれか
出力は、特賞〇個、一等〇個と個数で表示しよ
"""

import random
kuji_list=["特賞","一等","二等","はずれ"]
kekka_list=[]



for i in range(100):
    
    kekka=random.choice(kuji_list)
    kekka_list.append(kekka)
    
print(f"特賞は{kekka_list.count("特賞")}個")
print(f"一等は{kekka_list.count("一等")}個")
print(f"二等は{kekka_list.count("二等")}個")
print(f"はずれは{kekka_list.count("はずれ")}個")







