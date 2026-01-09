from tkinter import *
import PIL
from PIL import Image,ImageTk
from random import randint

root=Tk()
root.title("Rock Scissor Paper")
root.configure(background="#9b59b6")

r_img=ImageTk.PhotoImage(Image.open("r3.png"))
p_img=ImageTk.PhotoImage(Image.open("p2.png"))
s_img=ImageTk.PhotoImage(Image.open("s2.png"))

user_label=Label(root,image=s_img,bg="#9b59b6")
comp_label=Label(root,image=s_img,bg="#9b59b6")
comp_label.grid(row=1,column=0)
user_label.grid(row=1,column=4)

PlayerScore=Label(root,text=0,font=100,bg="#9b59b6",fg="white")
ComputerScore=Label(root,text=0,font=100,bg="#9b59b6",fg="white")
ComputerScore.grid(row=1,column=1)
PlayerScore.grid(row=1,column=3)

user_indicator=Label(root,font=50,text="USER",bg="#9b59b6",fg="white")
comp_indicator=Label(root,font=50,text="COMPUTER",bg="#9b59b6",fg="white")
user_indicator.grid(row=0,column=3)
comp_indicator.grid(row=0,column=1)

msg=Label(root,font=50,bg="#9b59b6",fg="white")
msg.grid(row=3,column=2)

def updateMsg(x):
    msg['text']=x

def updateUserScore():
    score=int(PlayerScore["text"])
    score += 1
    PlayerScore["text"] = str(score)
    
def updateCompScore():
    score=int(ComputerScore["text"])
    score += 1
    ComputerScore["text"] = str(score)

def checkwin(player,computer):
    if player == computer:
        updateMsg("It's a tie!")
    elif player == "rock": 
        if computer == "paper":
            updateMsg("You Loose!")
            updateCompScore()
        else:
            updateMsg("You Win!")
            updateUserScore()
    elif player == "paper": 
        if computer == "scissor":
            updateMsg("You Loose!")
            updateCompScore()
        else:
            updateMsg("You Win!")
            updateUserScore()
    elif player == "scissor": 
        if computer == "rock":
            updateMsg("You Loose!")
            updateCompScore()
        else:
            updateMsg("You Win!")
            updateUserScore()
    else:
        pass
    
choices=["rock","paper","scissor"]
def updateChoice(x):
    compChoice=choices[randint(0,2)]
    if compChoice == "rock":
        comp_label.configure(image=r_img)
    elif compChoice == "paper":
        comp_label.configure(image=p_img)
    else:
        comp_label.configure(image=s_img)

    if x=="rock":
        user_label.configure(image=r_img)
    elif x=="paper":
        user_label.configure(image=p_img)
    else:
        user_label.configure(image=s_img)
    checkwin(x,compChoice)
    

rock=Button(root,width=20,height=2,text="ROCK",bg="#FF3E4D",fg="white",command=lambda:updateChoice("rock")).grid(row=2,column=1)
paper=Button(root,width=20,height=2,text="PAPER",bg="#FAD02E",fg="white",command=lambda:updateChoice("paper")).grid(row=2,column=2)
scissor=Button(root,width=20,height=2,text="SCISSORS",bg="#0ABDE3",fg="white",command=lambda:updateChoice("scissor")).grid(row=2,column=3)
root.mainloop()

