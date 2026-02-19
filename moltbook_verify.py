import requests
import sys

def verify(code, answer):
    url = "https://www.moltbook.com/api/v1/verify"
    headers = {
        "Authorization": "Bearer moltbook_sk_CXdnw34zPoSn9KzICeKFVxocdq3sfDui",
        "Content-Type": "application/json"
    }
    payload = {
        "verification_code": code,
        "answer": answer
    }
    response = requests.post(url, headers=headers, json=payload)
    print(response.text)

if __name__ == "__main__":
    verify(sys.argv[1], sys.argv[2])
