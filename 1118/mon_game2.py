"""
2つのモンスターを（インスタンス）を作る
インスタンス名（変数はcha1,cha2とする）
1つめ.名前「カメ」、属性「水」、HP「500」
2つめ.名前「トカゲ」、属性「火」HP「500」
互いに5回アタックメソッドを使って攻撃する
最後にHPの多い方が勝ちとして
どちらが勝ったか出力する
（自由にprint文使ってHP残や攻撃量を出力しよう）
"""
import monster as m

cha1=m.Monster("kame","水",500)
cha2=m.Monster("tokage","火",500)

for i in range(5):
    dm=cha1.atack()
    cha2.mon_hp -= dm
    print(f"{cha1.mon_name}の攻撃。相手に{dm}のダメージ。{cha2.mon_name}のHPは{cha2.mon_hp}")

    dm=cha2.atack()
    cha1.mon_hp -= dm
    print(f"{cha2.mon_name}の攻撃。相手に{dm}のダメージ。{cha1.mon_name}のHPは{cha1.mon_hp}")

if cha1.mon_hp > cha2.mon_hp:
 print(f"{cha1.mon_name}の勝ち")

elif cha1.mon_hp <= cha2.mon_hp:
    print(f"{cha2.mon_name}の勝ち")

else:
    print("引き分け")

    

