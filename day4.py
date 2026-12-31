import requests

print("روز 4 گرفتن اطلاعات واقعی")

url= "https://api.github.com"

response= requests.get(url)

print ("وضعیت=",response.status_code)

if response.status_code==200:
    print("وصل")
    data= response.json()
    print("اطلاعات دریافت شده:")
    print("آدرس فعلی کاربر:",data.get("curret_user_url"))
    print("آدرس مخزن:",data.get("repository_url"))
else:
    print("خطا در دریافت اطلاعات")