q=["1. Which keyword is used to define a function in Python?",
   "2. What is the output of print(type([]))?",
   "3. How do you start a single-line comment in Python?"]
a=["A.define \nB.def \nC.func",
   "A.<class 'list'> \nB.<class 'array'> \nC.<class 'tuple'>",
   "A.// \nB./*  \nC.#",]
score=0
crt_ans=[1,0,2]
print("Quiz Started")
for i in range(len(q)):
    print(q[i])
    print(a[i])
    user_ans=input().upper()
    if(user_ans=="A" and crt_ans[i]==0):
        score+=1
    elif(user_ans=="B" and crt_ans[i]==1):
        score+=1
    elif(user_ans=="C" and crt_ans[i]==2):
        score+=1
    print()
print("Quiz completed")
print(f"your score={score} / {len(q)}")