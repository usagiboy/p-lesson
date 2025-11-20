"""
二つのモンスター型を作る
じぶん：名前は自由、属性「水」、HP400
相手(コンピュータ)：名前「cpu_tokage」、属性「火」HP400
5回勝負
コンピュータは3回目に回復
じぶんは各ターンごとに攻撃か回復か選べる（input文でaかｈを入力）
5回ターンを終えた後にHPの多い方が勝ち
"""

import monster as m

cha1=m.Monster("さめ","水",400)
cha2=m.Monster("cpu_tokage","火",400)



for i in range(5):
    user=input("k攻撃ならa。回復ならhを選択してください。守るならdを押してください。")
    if user=="a":
       dm=cha1.atack()
       cha2.mon_hp -= dm
       print(f"{cha1.mon_name}の攻撃。相手に{dm}のダメージ。{cha2.mon_name}のHPは{cha2.mon_hp}")

    else:
       if user=="h":
        cha1.heal()
        print(f"{cha1.mon_name}のHPは回復した。HPが{cha1.mon_hp}になりました。")

    else:
        if user=="d":
       


    if i == 2:
       cha2.heal()
       print(f"{cha2.mon_name}のHPは回復した。HPが{cha2.mon_hp}になりました。")

    else:
        dm=cha2.atack()
        cha1.mon_hp -= dm
        print(f"{cha2.mon_name}の攻撃。相手に{dm}のダメージ。{cha1.mon_name}のHPは{cha1.mon_hp}")
        print("-"*20)

if cha1.mon_hp > cha2.mon_hp:
 print(f"{cha1.mon_name}の勝ち")

elif cha1.mon_hp < cha2.mon_hp:
    print(f"{cha2.mon_name}の勝ち")

else:
    print("引き分け")
