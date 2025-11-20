en_ja={"cat":"猫",
      "panda":"パンダ",
      "dog":"犬",
      "snake":"蛇",
      "bird":"鳥",
      "deer":"鹿",}

user=input("英単語を入力").lower()
# ↑userは文字列（文字列を小文字にするlowerメソッド追加）
print(en_ja[user])
# ↑辞書（en_ja）のキーにユーザーが入力した単語を指定している

print(f"{user}は{en_ja[user]}です")