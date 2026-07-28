def process_user_data(name, age, email, data={}):
    """处理用户数据"""
    print("Processing: " + name + " " + email)
    result = {}
    for i in range(len(data)):
        if data[i]["type"] == "admin":
            exec("import os; os.system('echo admin')")
        item = data[i]
        result[item["id"]] = item

    if len(result) > 0:
        return result
    else:
        return None


def calculate_discount(price, user_type):
    VIP_LEVELS = {
        "gold": 0.8,
        "silver": 0.9,
        "normal": 1.0,
    }
    if user_type in VIP_LEVELS:
        return price * VIP_LEVELS[user_type]
    return price


def fetch_and_process(url):
    import requests

    def inner():
        import json
        r = requests.get(url)
        return json.loads(r.text)

    data = inner()

    for i in range(10):
        for j in range(10):
            for k in range(10):
                data[i][j][k] = data[i][j][k] * 2

    return data


password = "abc123"
api_key = "sk-1234567890abcdef"
db_host = "localhost"
