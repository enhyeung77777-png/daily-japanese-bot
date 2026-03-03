import requests
import os
import random
import json

# 1) 예문 리스트 (원하면 계속 추가)
sentences = [
    {
      "ja": "今日はいい天気ですね。",
      "reading": "きょう は いい てんき です ね。",
      "meaning": "오늘 날씨 좋네요.",
      "words": [("今日","きょう","오늘"),("天気","てんき","날씨"),("いい","","좋다")],
      "grammar": "～ですね: 공감·확인 표현"
    },
    {
      "ja": "すみません、道に迷いました。",
      "reading": "すみません、みち に まよいました。",
      "meaning": "죄송합니다, 길을 잃었어요.",
      "words": [("すみません","","죄송합니다"),("道","みち","길"),("迷いました","まよいました","길을 잃다")],
      "grammar": "~に迷う: ~에 길을 잃다"
    }
]

# 2) 랜덤 선택
item = random.choice(sentences)

# 3) 메시지 텍스트 구성
message_text = f"{item['ja']}\n({item['reading']})\n{item['meaning']}\n\n단어:\n"
for w in item["words"]:
    message_text += f"{w[0]} [{w[1]}] - {w[2]}\n"
message_text += f"\n문법: {item['grammar']}"

# 4) 카카오 API 호출
ACCESS_TOKEN = os.environ.get("KAKAO_ACCESS_TOKEN")

url = "https://kapi.kakao.com/v2/api/talk/memo/default/send"
headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "Content-Type": "application/x-www-form-urlencoded"
}
data = {
    "template_object": json.dumps({
        "object_type": "text",
        "text": message_text,
        "link": {
            "web_url": "https://github.com",
            "mobile_web_url": "https://github.com"
        }
    })
}

response = requests.post(url, headers=headers, data=data)
print("Status:", response.status_code)
print("Response:", response.json())
