from tkinter import*
import random

player1_score=0
player2_score=0
players = [None, None]
player=0
def start_game():
    global player

    players[0]=name1.get().capitalize() or "Player 1"
    players[1]=name2.get().capitalize() or "Player 2"
    player=random.choice(players)   #setting first the player in a random way

    info_label.config(text=player+ "'s turn")

    player1_score_label.config(text=(players[0]+"=0"))
    player2_score_label.config(text=(players[1]+"=0"))

    name_entry_frame.pack_forget()  # hide the name entry frame

    info_frame.pack(fill=BOTH,expand=True)
    score_frame.pack(fill=BOTH) #calling label frame and game frame after clicking the start button

    game_frame.pack(fill=BOTH,expand=True)
    reset_button.pack()

def next_turn(row,column):
    global player
    if check_winner() is False and buttons[row][column]["text"]=="":

        buttons[row][column]["text"] =player

        if check_winner() is False:
            player=players[1] if player==players[0] else players[0]
            info_label.config(text=(player  + "'s turn"))
        elif check_winner() is True:
            info_label.config(text=(player +" WINS"))
            if player==players[0]:
                global player1_score
                player1_score+=1
                player1_score_label.config(text=(str(player)+ "="+str(player1_score)))

            else:
                global player2_score
                player2_score += 1
                player2_score_label.config(text=(str(player) +"="+ str(player2_score)))

        elif check_winner()=="Tie":
            info_label.config(text="Tie !")

def check_winner():
    for row in range(3):
        if  buttons[row][0]["text"]==buttons[row][1]["text"]==buttons[row][2]["text"] !="":
            buttons[row][0].config(bg="green")
            buttons[row][1].config(bg="green")
            buttons[row][2].config(bg="green")
            return True
    for column in range(3):
        if buttons[0][column]["text"]==buttons[1][column]["text"]==buttons[2][column]["text"]!="":
            buttons[0][column].config(bg="green")
            buttons[1][column].config(bg="green")
            buttons[2][column].config(bg="green")
            return True
    if buttons[0][0]["text"]==buttons[1][1]["text"]==buttons[2][2]["text"] !="":
        buttons[0][0].config(bg="green")
        buttons[1][1].config(bg="green")
        buttons[2][2].config(bg="green")
        return True
    elif buttons[2][0]["text"]==buttons[1][1]["text"]==buttons[0][2]["text"] !="":
        buttons[2][0].config(bg="green")
        buttons[1][1].config(bg="green")
        buttons[0][2].config(bg="green")
        return True
    elif empty_space() is False:
        for row in range(3):
            for column in range(3):
                buttons[row][column].config(bg="yellow")
        return "Tie"


    else:
        return False

def empty_space():
    for row in range(3):
        for column in range(3):
            if buttons[row][column]["text"]=="":
                return True

    return False

def reset():
    global player
    player =random.choice(players)
    info_label.config(text=player +"'s turn")
    for row in range(3):
        for column in range(3):
            buttons[row][column].config(text="",bg="#7DEEE5")

#____________UI CREATION_____________________________________________

window=Tk()
window.title("Albin's first game")

#______First name entry frame creation ______________________

name_entry_frame=Frame(window)
name_entry_frame.pack()

player1=Label(name_entry_frame,text="Player 1:",font=("arial",15))
player1.grid(row=0,column=0)
name1=Entry(name_entry_frame,font=("arial",15))
name1.grid(row=0,column=1)

player2=Label(name_entry_frame,text="Player 2:",font=("arial",15))
player2.grid(row=1,column=0)
name2=Entry(name_entry_frame,font=("arial",15))
name2.grid(row=1,column=1)

start_button=Button(name_entry_frame,text="Start Game",font=("Arial",15),command=start_game)
start_button.grid(row=2,column=1)

#______________________game frame_________________________________________

info_frame=Frame(window)
info_label=Label(info_frame,font=("Arial",40),fg="white",bg="black")
info_label.pack(side=TOP,fill=BOTH,expand=True)

score_frame=Frame(window)
score_frame.columnconfigure(0,weight=1)
score_frame.columnconfigure(1,weight=1)
score_frame.columnconfigure(2,weight=1)

player1_score_label = Label(score_frame, font=("arial", 10),anchor="w",justify=LEFT)
player1_score_label.grid(row=0,column=0,sticky="w",padx=10)  # setting score label

player2_score_label = Label(score_frame,font=("arial", 10),anchor="e",justify=RIGHT)
player2_score_label.grid(row=0,column=2,sticky="e",padx=10)  # setting score label



#__________buttons creation___________________
game_frame=Frame(window)

buttons=[[None,None,None],
         [None,None,None],
         [None,None,None]]


for r in range(3):  #creating each button
    for c in range(3):
        buttons[r][c]=Button(game_frame,text="",font=("arial",30),width=5,height=2,bg="#7DEEE5",
                             wraplength=150,anchor="center",justify="center",
                             command=lambda row=r,column=c :next_turn(row,column))
        buttons[r][c].grid(row=r,column=c)

#__________reset button______________

reset_button=Button(window,text="Reset",font=("times new roman",20),
                    command=reset,bg="#f7d966")

window.mainloop()