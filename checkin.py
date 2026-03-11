import requests, re
from bs4 import BeautifulSoup

url="https://cs.shu.edu.cn/szdw/jsxx.htm"
headers = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 SLBrowser/9.0.6.8151 SLBChan/33 SLBVPV/64-bit"}
html = requests.get(url, headers=headers)
soup = BeautifulSoup(html.content, "lxml")
d=soup.find_all("p",{"class":"MsoNormal"})
diectory=[]
for i in d:
    diectory.append(i.text)

while(1):
    name=input()
    if name in diectory:
        print(diectory[diectory.index(name)+1])
        print(diectory[diectory.index(name) + 2])
        print(diectory[diectory.index(name) + 3])
        print(diectory[diectory.index(name) + 4])
        print(diectory[diectory.index(name) + 5])
    else:
        print("no")