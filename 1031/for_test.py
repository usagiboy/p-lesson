"""
適当な金額（整数）が入ったリストpriceを作る
リストの中身をひとつづつ取り出し
「税抜き〇円」
「税込み〇円」
と表示。（消費税10％）
"""

list_price=[1212,4545,7878,2323,5656]


for val in list_price:
    print(f"税抜き{val}円")
    tax_in=int(val*1.1)
    print(f"税込み{tax_in}円")
    print("-"*20)
    # 文字列＊整数だけはエラーにならない
