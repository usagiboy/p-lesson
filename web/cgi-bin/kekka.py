#!/usr/bin/env python3

#文字化け対応とエラー画面作成は今まで通り
import sys
import io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
import cgitb
cgitb.enable()


#新しい環境変数を使うためのモジュールの準備
import os
from urllib.parse import parse_qs

# CONTENT_LENGTHでフォームから送信されたデータのサイズを測る
content_length = int(os.environ.get('CONTENT_LENGTH', 0))

#送信されたデータを格納する（これはurlencoded型）
post_data = sys.stdin.read(content_length)

#urlencoded型を辞書形式に変更する関数
post_params = parse_qs(post_data, keep_blank_values=True, strict_parsing=False)
#↑これは辞書、キーがname属性、値がユーザーが入力したもの（リスト形式）

# 名字と名前を取得
user_name_list = post_params['name1'][0]
user_name_list2 = post_params['name2'][0]

from datetime import date
today=date.today()
y=today.year
m=today.month
d=today.day

from random import choice
kekka=choice(["大吉","中吉","吉","凶","大凶"])

#ヘッダーや言語設定・スタイルシートへのリンクなど
head_text = """<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<title>フォームの内容を受け取る</title>
<meta name="viewport" content="width=device-width">
<link rel="stylesheet" href="../style.css">
</head>
<body>
"""
#HTMLの終了タグ
foot_text = "</body></html>"

#ここから表示に必要な内容
# ↓この2行がブラウザで表示させるために必要
print("Content-type: text/html")
print("")

#ここから下は画面にでる
print(head_text)
print(f"<p>こんにちは！{user_name_list}{user_name_list2}さん！</p>")
print(f"<p>{y}年{m}月{d}日の運勢は{kekka}です。</p>")
print(foot_text)