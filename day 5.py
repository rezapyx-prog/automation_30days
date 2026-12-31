import requests

print("روز ۵ - گرفتن قیمت دلار")

url = "https://nerkh.jahankhahan.shop/data/live.json"

try:
    response = requests.get(url, timeout=10)
    
    if response.status_code == 200:
        data = response.json()
        print("کل داده‌ها:")
        print(data)
        
        # سعی می‌کنیم قیمت دلار را جدا کنیم
        rates = data.get("rates", {})
        dollar = rates.get("dollar")
        
        if dollar:
            print("\n--------------------------")
            print("قیمت دلار:", dollar, "تومان")
            print("تاریخ:", data.get("date"))
            print("ساعت:", data.get("time"))
        else:
            print("\nقیمت دلار پیدا نشد. ساختار داده را ببین.")
            
    else:
        print("خطا. کد وضعیت:", response.status_code)

except Exception as e:
    print("خطایی رخ داد:", e)