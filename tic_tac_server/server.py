import socket
import json

class player:
    def __init__(self):
        self.__name=""
        self.data=""
    def set_name_and_data(self,name,data):
        self.__data=data
        self.__name=name
    def get_name(self):
        return self.__name
    def get_data(self):
        return self.__data
class tictactoe:
    def __init__ (self,size):
        self.size=size 
        self.l=[]
        self.l1=[]
        for i in range(0,self.size):
            for j in range(1,self.size+1):
                    self.l1.append(str(j+self.size*i))
            self.l.append(self.l1)
            self.l1=[]

    
    def display(self):
        k=0
        print("\n\t\t","----"*self.size)
        for i in range(0,self.size):
            print("\t\t|",end="")
            for j in range(0,self.size):
                print("",self.l[i][j],"|",end="")
                k+=1
            print("\n\t\t","----"*self.size)
        print("\n") 
        
    def assign(self,p,pos):
        while(1):
            if (self.l  [(pos-1)//self.size][(pos-1)%self.size]!="X" and self.l  [(pos-1)//self.size][(pos-1)%self.size]!="O"):
                self.l[(pos-1)//self.size][(pos-1)%self.size]=p.get_data() 
                break
            else:
                print("position is already accupid. Please enter another position:")
                              
    def check(self):
        while True:
            X,O=0,0
            for i in self.l:   #[[],[],[],[],[]]  row wise
                s=''
                for j in i:
                    s+=str(j)
                if(s=='X'*self.size):
                    X=1
                    return 'X'
                    
                elif(s=='O'*self.size):
                    O=1
                    return 'O'
                    


            s1=''
            for j in range(0,self.size):    #[[],[],[],[],[]]  column wise
                s1=''
                for i in self.l: 
                    s1+=str(i[j])
                if(s1=='X'*self.size):
                    X=1
                    return 'X'
                
                elif(s1=='O'*self.size):
                    O=1
                    return 'O'
                     



            s2=''
            for i in range(0,self.size):   #[[],[],[],[],[]]  diagnol from L-R wise
                 s2+=str(self.l[i][i])
            if(s2=='X'*self.size):
                X=1
                return 'X'
                
            elif(s2=='O'*self.size):
                O=1
                return 'O'
                


            s3=''
            r,c=0,(self.size-1)
            for i in range(0,self.size):   #[[],[],[],[],[]]  diagnol from R-L wise
                 s3+=str(self.l[r][c])
                 r=r+1
                 c=c-1
            if(s3=='X'*self.size):
                return 'X'
                
            elif(s3=='O'*self.size):
                return 'O'
                

            if(X==0):
                return "No"
                
            elif(O==0):
                return "No"
                
    def reset(self):
        self.l=[]
        self.l1=[] 
        for i in range(0,self.size):
            for j in range(1,self.size+1):
                    self.l1.append(j+self.size*i)
            self.l.append(self.l1)
            self.l1=[]
        

# Create a socket (IPv4, TCP)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 

# Bind to IP and port
server_socket.bind(("0.0.0.0", 5000))  # "0.0.0.0" = listen on all interfaces

# Start listening (max 5 connections in queue)
server_socket.listen(2)
print("Server listening on port 5000...")

# Accept connection
player1_socket, addr1 = server_socket.accept()
print(f"Connected with {addr1}")

player2_socket, addr2 = server_socket.accept()
print(f"connected with {addr2}")




while(1):
    a=player1_socket.recv(1024).decode()
    if(a!="1" and a!="0"):
        player1_socket.send("0".encode())
        
    else:
        player1_socket.send("1".encode())
        break

while(1):
    b=player2_socket.recv(1024).decode()
    if(b!="1" and b!="0"):
        player2_socket.send("0".encode())    
    else:
        player2_socket.send("1".encode())
        break


while(a=="1" and b=="1"):
    player1_socket.send("\n\n\t\t\tTICK TACK TOE\n".encode())
    player2_socket.send("\n\n\t\t\tTICK TACK TOE\n".encode())
    board_s=player1_socket.recv(1024).decode()
    player2_socket.send(board_s.encode())
    board_size=int(board_s)
    cl=tictactoe(board_size)
    cl.reset()
    ps2=0
    p1=player()
    p2=player()
    a=player1_socket.recv(1024).decode()
    player2_socket.send(a.encode())
    b=player2_socket.recv(1024).decode()
    player1_socket.send(b.encode())
    p1.set_name_and_data(a,"X")
    p2.set_name_and_data(b,"O")
    player1_socket.send(json.dumps(cl.l).encode())
    player2_socket.send(json.dumps(cl.l).encode())
    for i in range((board_size*board_size//2)+1):
        p1_pos=int(player1_socket.recv(1024).decode())
        cl.assign(p1,p1_pos)
        player1_socket.send(json.dumps(cl.l).encode())
        player2_socket.send(json.dumps(cl.l).encode())
        print(cl.check())
        if(cl.check()!="No"):
            player1_socket.send("p1w".encode())
            player2_socket.send("p1w".encode())
            break
        else:
            player1_socket.send("No".encode())
            player2_socket.send("No".encode())
        if(ps2 < board_size*board_size//2):
            p2_pos=int(player2_socket.recv(1024).decode())
            cl.assign(p2,p2_pos)
            player1_socket.send(json.dumps(cl.l).encode())
            player2_socket.send(json.dumps(cl.l).encode())
            if(cl.check()!="No"):
                player1_socket.send("p2w".encode())
                player2_socket.send("p2w".encode())
                break
            else:
                player1_socket.send("No".encode())
                player2_socket.send("No".encode())
            ps2+=1
    if cl.check()=="No" :
        player1_socket.send("d".encode())
        player2_socket.send("d".encode())
    else:
        player1_socket.send("".encode())
        player2_socket.send("".encode())
    a=player1_socket.recv(1024).decode()
    b=player2_socket.recv(1024).decode()





    