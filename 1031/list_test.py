"""
ユーザーに数値をカンマ区切りで入力
例10，-2，5
小さい順に並び替え表示。数字の間にはハイフンを２０本
出力例
-2
--------

5

--------
"""

temp=input("数値をカンマ区切りで入力")
user=temp.split(",")
# ↑ここまででプリントすると数字に見えても文字列のリストになる
new_list=[]

# user.sort()
# user.reverse()
for val in user:
    new_list.append(int(val))
    
new_list.sort()
for val in new_list:

    
    print("-"*20)
    print(val)

