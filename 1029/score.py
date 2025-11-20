import random
# 国語の点数は？
# 算数の点数は？
# 合計点は◎ですと出力

ja=input("国語？")
ma=input("算数？")
# input関数の戻り値は文字列になる性質がある
# 計算するためには整数型か小数型に直す
total=int(ja)+int(ma)
print("合計",total,"点")