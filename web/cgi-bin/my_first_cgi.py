#!/usr/bin/env python3
import sys
import io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
import cgitb
cgitb.enable()


#下２行がブラウザで表示させるために必要
print('Content-type: text/html')
print('')


import datetime as dt
today=dt.date.today()


#ヘッダーや言語設定・スタイルシートへのリンクなど
head_text="""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<title>トップページ：初めてのpython</title>
<meta name="viewport" content="width=device-width">
<link rel="stylesheet" href="../style.css">

</head>

<body>
"""

#HTMLの終了タグ
foot_text="</body></html>"

#ここから下は表示したい内容
#日本語文字化けする
print(head_text)
print(f"<p>今日は{today}です。</p>")
print('<img src="../cat.png" alt="画像" width="200" height="200">')
print(foot_text)

