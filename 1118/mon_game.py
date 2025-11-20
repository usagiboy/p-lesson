"""
初期化メソッドの練習
2つのモンスターを（インスタンス）を作る
インスタンス名（変数はcha1,cha2とする）
1つめ.名前「カメ」、属性「水」、HP「500」
2つめ.名前「トカゲ」、属性「火」HP「600」
それぞれの名前とヒットポイントを出力
出力例：名前はkame、ヒットポイントは500です
"""

import monster as m

cha1=m.Monster("kame","水",500)
cha2=m.Monster("tokage","火",600)

print(f"名前は{cha1.mon_name}、ヒットポイントは{cha1.mon_hp}です。")
print(f"名前は{cha2.mon_name}、ヒットポイントは{cha2.mon_hp}です。")

"""
attckメソッドをつかって、相手に1回づつ攻撃をします。
ダメージの値と残りのHPを出力しましょう
出力例：kameの攻撃。相手に50のダメージ。tokageのHPは550
"""
dm=cha1.atack()
cha2.mon_hp -= dm
print(f"{cha1.mon_name}の攻撃。相手に{dm}のダメージ。{cha2.mon_name}のHPは{cha2.mon_hp}")

dm=cha2.atack()
cha1.mon_hp -= dm
print(f"{cha2.mon_name}の攻撃。相手に{dm}のダメージ。{cha1.mon_name}のHPは{cha1.mon_hp}")




