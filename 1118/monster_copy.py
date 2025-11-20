"""
モンスター型を作るクラスです。
引数は3つ。
名前（任意の文字列）
属性（水、火、草のどれかの文字列）
#ヒットポイント（300-500の整数）を与えます
攻撃魔法atackメソッドを持っています。
50-80までの値を返して相手のヒットポイント減らします
回復魔法healメソッドを持っています
戻り値はなく自分のHPを25回復します
"""
import random as r
class Monster:
    def __init__(self,name,att,hp,df):
        self.mon_name = name
        self.mon_att = att
        self.mon_hp = hp
        self.mon_df = df
        self.max_hp = hp
    
    def atack(self):
        return r.randint(50,80)
    
    def heal(self):
        self.mon_hp += 25
        if self.mon_hp > self.max_hp:
            self.mon_hp = self.max_hp

    def df(self):
        return r.randint(0)
        