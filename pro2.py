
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
n=[2,1,4,6]
bargraph(n)




class bike:

    def __init__(self,m,y,c):
        self.model=m
        self.year=y
        self.color=c
    def speed(self):
        return"the bike is moving at 20 mph"
    def display(self):
        return f"this is a {self.year} {self.color} {self.model} bike"
    
bullet=bike("bullet",2020,"Black")
print(bullet.speed())
print(bullet.display())
