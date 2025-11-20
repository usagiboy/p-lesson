import sys
import io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
import cgitb
cgitb.enable()

# フォームからデータを受け取る
import cgi
param_data=cgi.FieldStorage()
vvv=param_data.getvalue("voice")
nnn=int(param_data.getvalue("num"))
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
for i in range(nnn):
    print(f"<p>{vvv}</p>")

print(foot_text)