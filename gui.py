from tkinter import *
from PIL import Image, ImageTk
import action

import speech_to_text

root = Tk()
root.title("AI Assistant")
root.geometry("550x675")
root.resizable(False, False)
root.config(bg="#6F8FAF")

def ask():
   user_val = speech_to_text.speech_to_text()
   bot_val = action.Action(user_val)
   text.insert(END, "User---->"+ user_val+"\n")
   if bot_val != None:
       text.insert(END , "BOT <---" + str(bot_val)+ "\n")
   if bot_val =="ok sir":
       root.destroy()


def send():
    send = Entry.get()
    bot = action.Action(send)
    text.insert(END, "User---->" + send + "\n")
    if bot != None:
        text.insert(END, "BOT <---" + str(bot )+ "\n")
    if bot == "ok sir":
        root.destroy()



def del_text():
    text.delete('1.0', "end")

Frame = LabelFrame(root , padx=100, pady=7 , borderwidth=3, relief="raised")
Frame.grid(row = 0, column= 1 , padx=55, pady= 10)

#text level
text_label = Label(Frame, text="AI Assistsnt", font=("comic Sans ms ",14, "bold"), bg="#356696")
Frame.config(bg="#6F8FAF")
text_label.grid(row= 0 , column= 0 , padx= 20 , pady= 10)

# Load image (path must match an existing file name)
image = ImageTk.PhotoImage(Image.open("image/gasim.png"))
image_label = Label(Frame, image=image, bg="#6F8FAF")
image_label.grid(row=1 , column =0 , pady= 20)




text = Text(root, font=('courier 10 bold'), bg='#356696')
text.grid(row=2, column=0)
text.place(x= 100, y=375, width=375, height=100)

Entry= Entry(root, justify=CENTER)
Entry.place(x=100, y=500, width=350, height=30)








Button1 = Button(root,text ="ASK" ,bg="#356696" , padx=40 ,pady=16, borderwidth=3, relief=SOLID, command=ask)
Button1.place(x= 70, y=575)

Button2 = Button(root,text ="Send" ,bg="#356696" , padx=40 ,pady=16, borderwidth=3, relief=SOLID, command=send)
Button2.place(x= 400, y=575)

Button3 = Button(root,text ="Delete" ,bg="#356696" , padx=40 ,pady=16, borderwidth=3, relief=SOLID, command=del_text)
Button3.place(x= 225, y=575)
root.mainloop()


