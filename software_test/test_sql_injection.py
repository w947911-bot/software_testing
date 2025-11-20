import requests

url = "http://127.0.0.1:5000/login"
payload = {'username': "' OR 1=1 --", 'password': 'password'}  # 单引号包裹字典，避免冲突
headers = {'Content-Type': 'application/json'}

res = requests.post(url, json=payload, headers=headers)  # 用json参数自动序列化

if res.json().get("success"):
    print("存在SQL注入漏洞")
else:
    print("防护有效")