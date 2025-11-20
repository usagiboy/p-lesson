import turtle
# オリジナルの亀クラスを作る
class Kame(turtle.Turtle):
    def __init__(self,line,fill):
        super().__init__()#親の初期化メソッド呼び出す
        self.shape("turtle")
        self.shapesize(2,2,3)
        self.color(line,fill)

# 初期化メソッド（オリジナル亀クラス作る）
kame_test=Kame("pink","orange")
#↑これだけで亀の形になり、色が変わる


turtle.done()
