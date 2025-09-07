import socket
import json


def display(size,l):
        k=0
        print("\n\t\t","----"*size)
        for i in range(0,size):
            print("\t\t|",end="")
            for j in range(0,size):
                print("",l[i][j],"|",end="")
                k+=1
            print("\n\t\t","----"*size)
        print("\n")



# Create a socket
player1_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server (replace with server’s IP address)
player1_socket.connect(("10.118.251.73", 5000))

a=input("To start game enter 1, To exit 0 :")
player1_socket.send(str(a).encode())

while(1):
    if(player1_socket.recv(1024).decode()=="0"):
        print("enter a valid input:")
        a=input("To start game enter 1, To exit 0 :")
        player1_socket.send(str(a).encode())
    else:
        break

while(a=="1"):
    ps2=0
    print(player1_socket.recv(1024).decode())
    board_size=int(input("Enter board size:"))
    player1_socket.send(str(board_size).encode())
    name1 = input("Enter your name: ")
    player1_socket.send(name1.encode())
    name2=player1_socket.recv(1024).decode()
    print(f"player 2 name is:{name2}")
    l=json.loads(player1_socket.recv(1024).decode())
    display(int(board_size),l)
    for i in range((board_size*board_size//2)+1):
        pos=int(input(f"{name1} enter your position (1-{board_size*board_size}) : "))
        player1_socket.send(str(pos).encode())
        l=json.loads(player1_socket.recv(1024).decode())
        display(int(board_size),l)
        c1=player1_socket.recv(1024).decode()
        if (c1=="p1w"):
            print(f"Winner is {name1}")
            break
        if(ps2 < (board_size*board_size)//2):
            print(f"waiting for {name2} to play...")
            l=json.loads(player1_socket.recv(1024).decode())
            display(int(board_size),l)
            c2=player1_socket.recv(1024).decode()
            if (c2=="p2w"):
                print(f"Winner is {name2}")
                break
            ps2+=1
    d=player1_socket.recv(1024).decode()
    if(d=="d"):
        print("The Match is a TIE") 
    a=input("To start game enter 1, To exit 0 : ")
    player1_socket.send(str(a).encode())
