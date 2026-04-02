import re
import json

# LLMから返ってきたと想定されるテキスト（JSONモードでもたまに前後に文字が入ることがあります）
llm_response = """
Here is the extracted data:
{
    "date": "2023/10/25",
    "total_amount": "15,800円",
    "vendor": "Apple Store"
}
"""

# 1. JSON部分だけを抽出する正規表現
# { } で囲まれた範囲を抜き出す
json_match = re.search(r'\{.*\}', llm_response, re.DOTALL)

if json_match:
    json_str = json_match.group()
    data = json.loads(json_str)
    
    # 2. 抽出した値が「期待したフォーマット」かチェックする
    # 例：金額から「数字だけ」を取り出す (15800)
    amount_str = data.get("total_amount", "")
    amount_digits = re.sub(r'\D', '', amount_str) # \D は数字以外を削除
    
    # 例：日付が YYYY/MM/DD 形式かチェック
    date_str = data.get("date", "")
    if re.match(r'\d{4}/\d{2}/\d{2}', date_str):
        print(f"有効な日付です: {date_str}")
    
    print(f"数値のみの金額: {amount_digits}")
