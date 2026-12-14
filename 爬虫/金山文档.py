import requests

url='https://365.kdocs.cn/l/cji5UgnIRw7i'
responses = requests.get(url)
print(responses.text)