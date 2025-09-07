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
player2_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server (replace with server’s IP address)
player2_socket.connect(("10.118.251.73", 5000))

b=input("To start game enter 1, To exit 0 :")
player2_socket.send(str(b).encode())

while(1):
    if(player2_socket.recv(1024).decode()=="0"):
        print("enter a valid input:")
        b=input("To start game enter 1, To exit 0 :")
        player2_socket.send(str(b).encode())
    else:
        break

while(b=="1"):
    ps2=0
    print(player2_socket.recv(1024).decode())
    board_s=player2_socket.recv(1024).decode()
    board_size=int(board_s)
    name1=player2_socket.recv(1024).decode()
    print(f"player 1 name is:{name1}")
    name2=input("Enter your name: ")
    player2_socket.send(name2.encode())
    l=json.loads(player2_socket.recv(1024).decode())
    display(board_size,l)
    for i in range((board_size*board_size//2)+1):
        print(f"waiting for {name1} to play...")
        l=json.loads(player2_socket.recv(1024).decode())
        display(int(board_size),l)
        c1=player2_socket.recv(1024).decode()
        if (c1=="p1w"):
            print(f"Winner is {name1}")
            break
        if (ps2 < board_size*board_size//2):
            pos=int(input(f"{name2} enter your position (1-{board_size*board_size}) : "))
            player2_socket.send(str(pos).encode())
            l=json.loads(player2_socket.recv(1024).decode())
            display(int(board_size),l)
            c2=player2_socket.recv(1024).decode()
            if (c2=="p2w"):
                print(f"Winner is {name2}")
                break
            ps2+=1
    d=player2_socket.recv(1024).decode()
    if(d=="d"):
        print("The Match is a TIE")
    b=input("To start game enter 1, To exit 0 :")
    player2_socket.send(str(b).encode())
    