import requests
print("روز سوم_ درخواست اینترنتی")
response= requests.get('https://www.google.com')
print("محتوای پاسخ(بخشی از آن):")
print(response.text[:300])