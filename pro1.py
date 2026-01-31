s='AICW traing for BCA @'
print(s[-16:-8])
print(s.capitalize())
print(s.title())
print(s.isupper())
print(s.islower())
print(s.replace('AICW','@'))
print(s.split())
print(s.split('@'))
print(s.find('@'))
print(s.join('AICW'))
print(s.lower())
print(s.upper())
sss=s.split()
print(sss)
new='_'.join(sss)
print(new)
li=[True,1,2,100,'Bob','Alice']
print(li[0:10])
li.append(3.14)
li.extend(['David','Eve'])
a=li.pop()
print(li,a)
print(li.index('Bob'))
print(li[2])
t=(8,5,9,5,1,10)
shorted_t=tuple(sorted(t))
print(shorted_t)
Employee={"Name":"johnn","Age":32,"Salary":26000,"compnay":"TCS"}
print(Employee.items())
print(Employee.keys())
print(Employee.update({"Age":32}))
print(Employee.items())
s1={1,5,'bb'}
s2={3,5,'cc'}
s3=s1.union(s2)
print(s3)
s4=s1.intersection(s2)
s3.update({10,'dd'})
print(s3)
n=7
for i in range(1,n+1):
    print('*' * i)



def bargraph(n):
    for i in n: 
        print('*'*i)
n=[2,10,4,6,8,0,1]
bargraph(n)



def bargraph(n):
    r=max(n)
    c=len(n)
    for i in range(1,r+1):
         for j in range(1,c+1):
                if r-n[j-1]>i-1:
                 print('  ',end='')
                else:
                    print('* ',end='')
                    print()   
n=[2,10,4,6]
bargraph(n)

