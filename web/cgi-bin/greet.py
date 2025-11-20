#!/usr/bin/env python3
import sys
import io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
import cgitb
cgitb.enable()

# フォームからデータを受け取る
import cgi
param_data=cgi.FieldStorage()
myname=param_data.getvalue("user_name")
myname2=param_data.getvalue("user_name2")

# ↑getvalueの引数にformのname属性を指定すると
# ユーザの入力した内容を取得できる

head_text="""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<title>トップページ：初めてのpython2</title>
<meta name="viewport" content="width=device-width">
<link rel="stylesheet" href="../style.css">

</head>

<body>
"""

#HTMLの終了タグ
foot_text="</body></html>"

#ここから下は表示したい内容
#下２行がブラウザで表示させるために必要
print("Content-type:text/html")
print("")

#ここから下は画面に出る
print(head_text)
print(f"<p>こんにちは！{myname}{myname2}さん</p>")
print(foot_text)

