class tictac:
    def display(self,l):
        k=0
        print("\n\t\t-------------")
        for i in range(0,3):
            print("\t\t|",end="")
            for j in range(0,3):
                print("",l[k],"|",end="")
                k+=1
            print("\n\t\t-------------")
        print("\n")    
    
    def check(self,l):
        if l[0]==l[1]==l[2] and l[0]!="-" :
            return  l[0]
        elif l[3]==l[4]==l[5] and l[3]!="-" :
            return  l[3]
        elif l[6]==l[7]==l[8] and l[8]!="-" :
            return  l[7]
        elif l[0]==l[4]==l[8] and l[4]!="-" :
            return  l[4]
        elif l[2]==l[4]==l[6] and l[2]!="-" :
            return  l[2]
        elif l[0]==l[3]==l[6] and l[3]!="-" :
            return  l[3]
        elif l[1]==l[4]==l[7] and l[4]!="-" :
            return  l[4]
        elif l[2]==l[5]==l[8] and l[2]!="-" :
            return  l[2]
        else:
            return "No"
 
    def assign(self,l,pos,data):
        l[pos-1]=data

class player1:
    name=""
    pos=-1
    data="X"

class player2:
    name=""
    pos=-1
    data="O"
    


ds=tictac()
p1=player1()
p2=player2()
ps2=0

while(1):
    a=int(input("To start game enter 1, To exit 0 : "))
    if(a!=1 and a!=0):
        print("Enter a valid Input")
    else:break
while(a==1):
    ps2=0
    l=["1","2","3","4","5","6","7","8","9"]
    p1.name=input("Enter Player 1 Name : ")
    p2.name=input("Enter Player 2 Name : ")
    ds.display(l)
    for i in range(5):
        p1.pos=int(input("Player 1 Enter Your Position (1-9) : "))
        ds.assign(l,p1.pos,p1.data)
        ds.display(l)
        if(ds.check(l)!="No"):
            print(f"Winner is {p1.name}")
            break
        if(ps2 < 4):
            p2.pos=int(input("Player 2 Enter Your Position (1-9) : "))
            ds.assign(l,p2.pos,p2.data)
            ds.display(l)
            if(ds.check(l)!="No"):
                print(f"Winner is {p2.name}")
                break
            ps2+=1
    if ds.check(l)=="No":
        print("The Match is a TIE")
    a=int(input("To start game enter 1, To exit 0 : "))
