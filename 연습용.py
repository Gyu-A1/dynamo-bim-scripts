'''
문제 1 — 숫자형

'''
width = 7
height =3
print(width * height) #넓이
print(width*2 + height *2) #둘레
print(width % height) #나머지  


'''
문제 2 — 문자열

'''
address = "서울시 영통구 매탄동"
print(len(address)) # 전체길이
print(address[4:7]) # 슬라이싱
print(address + "302호") #전체 주소



'''
문제 3 — 리스트

'''

stc = ["기둥", "보", "슬래브", "벽체"]
stc.append("브레이싱")
stc.remove("슬래브")
print(stc)




'''
문제 4 — 튜플
'''
point = 3, 7
x, y = point
print(x)
print(y)


'''
문제 5 — 딕셔너리
'''

pythonmember = {"이름": "B1", "폭": 300, "높이": 600}
print(pythonmember["이름"])

pythonmember["길이"] = 5000

print(list(pythonmember.keys()))
