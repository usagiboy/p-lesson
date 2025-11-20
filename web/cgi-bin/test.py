"""
CGIモジュールが使えなくなった（3.13以降）ので
その場合は別の標準モジュールを使います。
"""

import os
import sys
from urllib.parse import parse_qs

# CONTENT_LENGTHでフォームから送信されたデータのサイズを測る
content_length = int(os.environ.get('CONTENT_LENGTH', 0))

#送信されたデータを格納する（これはurlencoded型）
post_data = sys.stdin.read(content_length)

#urlencoded型を辞書形式に変更する関数
post_params = parse_qs(post_data, keep_blank_values=True, strict_parsing=False)

# 'user_name' の値を取得
user_name_list = post_params['user_name']
user_name_str = user_name_list[0]

import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='UTF-8')

html_body=f'''
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>test</title>
</head>
<body>
    <p>{user_name_str}さん、こんにちは！</p>
</body>
</html>
'''

print("Content-type: text/html")
print("")
print(html_body)