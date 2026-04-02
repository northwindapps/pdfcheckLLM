import os
import fitz  # PyMuPDF
from openai import OpenAI

# 1. PDFからテキストを抽出
doc = fitz.open("document.pdf")
text = ""
for page in doc:
    text += page.get_text()

# 2. AI（GitHub ModelsやOpenAI）にプロンプトを送る
import os
from openai import OpenAI

# 環境変数 "OPENAI_API_KEY" を使うのが一般的です
client = OpenAI(api_key="API_HERE")
response = client.chat.completions.create(
    model="gpt-4o",  # または gpt-3.5-turbo-0125 など
    messages=[
        {"role": "system", "content": "You are a helpful assistant designed to output JSON."}, # ここに "JSON" を入れる
        {"role": "user", "content": f"Please look at the following text, extract cooporate entity and person names? : {text}"}
    ],
    response_format={"type": "json_object"}
)



print(f"抽出されたテキスト: {text[:100]}...") # 最初の100文字を確認

print(response.choices[0].message.content)