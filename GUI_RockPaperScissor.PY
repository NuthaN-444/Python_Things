# ------- Rock Paper Scissor Game -------

from tkinter import*    #to create application window
from tkinter import messagebox  #for popup message
import random   # To make computer’s choice randomly between ( r , p , s )

# to access Throughout the program
global userChoice
global computerChoice
global result


#  To track scores during the game.
userPoints=computerPoints=0


# This Function Works When User Clicks on Rock Button
def rockfunc():
    global userPoints,computerPoints

    userChoice='r'
    userChoiceText = Label(root,text="Your Choice :         🪨",fg="black",font=('roboto',40),bg='white').place(x=700,y=300)  #prints user choice on window
    computerChoice = random.choice(choices)  # computer choose the Random symbol
    computerLabel = Label(root,text=f"Computer Choice : {emojis[computerChoice]}",fg="black",font=('roboto',40),bg='white').place(x=700,y=360)  # prints computer symbol
    if userChoice == computerChoice:
        Label(root,text="Tie",fg="black",width=10,font=('roboto',40),bg='white').place(x=800,y=480)
        Label(root,text=f"Your Points : {userPoints}",fg="black",width=15,font=('roboto',30),bg='white').place(x=400,y=600)
        Label(root,text=f"Computer Points : {computerPoints}",fg="black",width=17,font=('roboto',30),bg='white').place(x=1200,y=600)


      # all loosing possiblities conditions if the condition true prints You loose
    elif ((userChoice == 'r' and computerChoice == 'p') or (userChoice == 'p' and computerChoice == 's') or (userChoice == 's' and computerChoice == 'r')) :
        Label(root,text="Lose",fg="red",width=10,font=('roboto',40),bg='white').place(x=800,y=480)  #prints lose
        computerPoints+=1     # computer Points Update by 1
        Label(root,text=f"Your Points : {userPoints}",fg="black",width=15,font=('roboto',30),bg='white').place(x=400,y=600)   
        Label(root,text=f"Computer Points : {computerPoints}",fg="black",width=17,font=('roboto',30),bg='white').place(x=1200,y=600)

       
      # all winning possiblities conditions if the condition true prints You won
    elif ((userChoice == 'p' and computerChoice == 'r') or (userChoice == 's' and computerChoice == 'p') or (userChoice == 'r' and computerChoice == 's')) :
          Label(root,text="Win",fg="green",width=10,font=('roboto',40),bg='white').place(x=800,y=480)
          userPoints+=1
          Label(root,text=f"Your Points : {userPoints}",fg="black",width=15,font=('roboto',30),bg='white').place(x=400,y=600)
          Label(root,text=f"Computer Points : {computerPoints}",fg="black",width=17,font=('roboto',30),bg='white').place(x=1200,y=600)


    # if User Or Computer Hits 10 Points the game will End
    if(userPoints == 10 ):  
        messagebox.showinfo("Result","You Win")
        exit(1)
    elif(computerPoints == 10):
        messagebox.showinfo("Result","Computer Wins")
        exit(1)




# This Function Works When User Clicks on Paper Button
def paperfunc():
    global userPoints,computerPoints


    userChoice='p'
    userChoiceText = Label(root,text="Your Choice :         📃",fg="black",font=('roboto',40),bg='white').place(x=700,y=300)  #prints user choice on window
    computerChoice = random.choice(choices) # computer choose the Random symbol
    computerLabel = Label(root,text=f"Computer Choice : {emojis[computerChoice]}",fg="black",font=('roboto',40),bg='white').place(x=700,y=360)  # prints computer symbol

    # If user And Computer Choose Same Symbom Prints Tie
    if userChoice == computerChoice:
        Label(root,text="Tie",fg="black",width=10,font=('roboto',40),bg='white').place(x=800,y=480)
        Label(root,text=f"Your Points : {userPoints}",fg="black",width=15,font=('roboto',30),bg='white').place(x=400,y=600)
        Label(root,text=f"Computer Points : {computerPoints}",fg="black",width=17,font=('roboto',30),bg='white').place(x=1200,y=600)


      # all loosing possiblities conditions if the condition true prints You loose
    elif ((userChoice == 'r' and computerChoice == 'p') or (userChoice == 'p' and computerChoice == 's') or (userChoice == 's' and computerChoice == 'r')) :
        Label(root,text="Lose",fg="red",width=10,font=('roboto',40),bg='white').place(x=800,y=480)
        computerPoints+=1
        Label(root,text=f"Your Points : {userPoints}",fg="black",width=15,font=('roboto',30),bg='white').place(x=400,y=600)
        Label(root,text=f"Computer Points : {computerPoints}",fg="black",width=17,font=('roboto',30),bg='white').place(x=1200,y=600)



      # all winning possiblities conditions if the condition true prints You won
    elif ((userChoice == 'p' and computerChoice == 'r') or (userChoice == 's' and computerChoice == 'p') or (userChoice == 'r' and computerChoice == 's')) :
          Label(root,text="Win",fg="green",width=10,font=('roboto',40),bg='white').place(x=800,y=480)
          userPoints+=1
          Label(root,text=f"Your Points : {userPoints}",fg="black",width=15,font=('roboto',30),bg='white').place(x=400,y=600)
          Label(root,text=f"Computer Points : {computerPoints}",fg="black",width=17,font=('roboto',30),bg='white').place(x=1200,y=600)

    # if User Or Computer Hits 10 Points the game will End  
    if(userPoints == 10 ):
        messagebox.showinfo("Result","You Win")
        exit(1)
    elif(computerPoints == 10):
        messagebox.showinfo("Result","Computer Wins")
        exit(1)



# This Function Works When User Clicks on scissor Button
def scissorfunc():
    global userPoints,computerPoints
    
    userChoice='s'
    userChoiceText = Label(root,text="Your Choice :         ✂️",fg="black",font=('roboto',40),bg='white').place(x=700,y=300)  #prints user choice on window
    computerChoice = random.choice(choices)   # computer choose the Random symbol
    computerLabel = Label(root,text=f"Computer Choice : {emojis[computerChoice]}",fg="black",font=('roboto',40),bg='white').place(x=700,y=360)  # prints computer symbol
    if userChoice == computerChoice:
        Label(root,text="Tie",fg="black",width=10,font=('roboto',40),bg='white').place(x=800,y=480)
        Label(root,text=f"Your Points : {userPoints}",fg="black",width=15,font=('roboto',30),bg='white').place(x=400,y=600)
        Label(root,text=f"Computer Points : {computerPoints}",fg="black",width=17,font=('roboto',30),bg='white').place(x=1200,y=600)
       


      # all loosing possiblities conditions if the condition true prints You loose
    elif ((userChoice == 'r' and computerChoice == 'p') or (userChoice == 'p' and computerChoice == 's') or (userChoice == 's' and computerChoice == 'r')) :
        Label(root,text="Lose",fg="red",width=10,font=('roboto',40),bg='white').place(x=800,y=480)
        computerPoints+=1
        Label(root,text=f"Your Points : {userPoints}",fg="black",width=15,font=('roboto',30),bg='white').place(x=400,y=600)
        Label(root,text=f"Computer Points : {computerPoints}",fg="black",width=17,font=('roboto',30),bg='white').place(x=1200,y=600)



      # all winning possiblities conditions if the condition true prints You won
    elif ((userChoice == 'p' and computerChoice == 'r') or (userChoice == 's' and computerChoice == 'p') or (userChoice == 'r' and computerChoice == 's')) :
          Label(root,text="Win",fg="green",width=10,font=('roboto',40),bg='white').place(x=800,y=480)
          userPoints+=1
          Label(root,text=f"Your Points : {userPoints}",fg="black",width=15,font=('roboto',30),bg='white').place(x=400,y=600)
          Label(root,text=f"Computer Points : {computerPoints}",fg="black",width=17,font=('roboto',30),bg='white').place(x=1200,y=600)


    # if User Or Computer Hits 10 Points the game will End  
    if(userPoints == 10 ):
        messagebox.showinfo("Result","You Win")
        exit(1)
    elif(computerPoints == 10):
        messagebox.showinfo("Result","Computer Wins")
        exit(1)



root = Tk()   #creating the main application window
root.title("RockPaperScissors")   #title of the window
root.configure(background='white')  #background Color
root.geometry('1800x1800')  #Size of Application Window 



Label(root,text='RocK PapeR ScissorR',fg='red',font=("roboto",50,'bold'),bg='white').place(x=630,y=60)  #Heading Of the Page

rockbtn = Button(root,text='🪨Rock',width=8,font=("roboto",20),command=rockfunc).place(x=700,y=800)     #Rock Button
paperbtn = Button(root,text='📃Paper',width=8,font=("roboto",20),command=paperfunc).place(x=900,y=800)  #paper Button
scissorbtn = Button(root,text='✂️Scissor',font=("roboto",20),command=scissorfunc).place(x=1100,y=800)   #Scissor Button

  
# To display emojis for better user experience
emojis = {'r':'🪨' , 'p':'📃' , 's':'✂️'}   


# Here in Tuple stores characters for Rock(R) paper(P) scissors(S) 
choices = ('r','p','s')       # Computer Picks random choice from this tuple  





root.mainloop()   # this line Holds the window