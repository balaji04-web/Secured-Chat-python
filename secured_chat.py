from tkinter import *
from tkinter import ttk

win = Tk()
win.geometry("500x500")
win.config(bg="grey")
win.title("Message Encryption")

en = Label(win, text="Message Encryption", fg="white", bg="red", font=("times", 15, "bold"))
en.pack(pady=40)

ent = Entry(win, fg="black", bg="white", font=("times", 15, "bold"))
ent.pack(pady=10)

def result():
    user = ent.get()
    msg = ""
    
    for char in user.upper():
        if char == 'A':
            msg += "@"
        elif char == 'B':
            msg += "#"
        elif char == 'C':
            msg += "₹"
        elif char == 'D':
            msg += "&"
        elif char == 'E':
            msg += "-"
        elif char == 'F':
            msg += "+"
        elif char == 'G':
            msg += "("
        elif char == 'H':
            msg += ")"
        elif char == 'I':
            msg += "/"
        elif char == 'J':
            msg += "*"
        elif char == 'K':
            msg += "^"
        elif char == 'L':
            msg += ":"
        elif char == 'M':
            msg += ";"
        elif char == 'N':
            msg += "!"
        elif char == 'O':
            msg += "?"
        elif char == 'P':
            msg += "~"
        elif char == 'Q':
            msg += "`"
        elif char == 'R':
            msg += "|"
        elif char == 'S':
            msg += "•"
        elif char == 'T':
            msg += "√"
        elif char == 'U':
            msg += "™"
        elif char == 'V':
            msg += "÷"
        elif char == 'W':
            msg += "×"
        elif char == 'X':
            msg += "§"
        elif char == 'Y':
            msg += "∆"
        elif char == 'Z':
            msg += "€"
        elif char == ' ':
            msg += "_"
        else:
            msg += char 
            
    ent.delete(0, END) 
    ent.insert(END, msg) 

sub = Button(win, text="Submit", fg="white", bg="Green", font=("times", 15, "bold"), command=result)
sub.pack(pady=10)

def copy():
    win.clipboard_clear()  
    win.clipboard_append(ent.get())

cpy = Button(win, text="Copy", fg="white", bg="blue", font=("times", 15, "bold"),command=copy)
cpy.pack(pady=10)

def paste1():
 paste_text = win.clipboard_get()
 ent.delete(0, END) 
 ent.insert(END,paste_text) 
    
pst1 = Button(win, text="Paste", fg="white", bg="blue", font=("times", 15, "bold"),command=paste1)
pst1.pack(pady=10)

def clear():
 ent.delete(0,END)

clr = Button(win, text="Clear", fg="white", bg="red", font=("times", 15, "bold"),command=clear)
clr.pack(pady=10)

#-----____---_---_-_--_-_-_-_-_--_-_-_-_-_-_-_-_--_-_-_-#

en1 = Label(win, text="Message Decryption", fg="white", bg="green", font=("times", 15, "bold"))
en1.pack(pady=40)

ent1 = Entry(win, fg="black", bg="white", font=("times", 15, "bold"))
ent1.pack(pady=10)

def result1():
    user = ent.get()
    msg = ""
    
    for char in user.upper():
        if char == '@':
            msg += "A"
        elif char == '#':
            msg += "B"
        elif char == '₹':
            msg += "C"
        elif char == '&':
            msg += "D"
        elif char == '-':
            msg += "E"
        elif char == '+':
            msg += "F"
        elif char == '(':
            msg += "G"
        elif char == ')':
            msg += "H"
        elif char == '/':
            msg += "I"
        elif char == '*':
            msg += "J"
        elif char == '^':
            msg += "K"
        elif char == ':':
            msg += "L"
        elif char == ';':
            msg += "M"
        elif char == '!':
            msg += "N"
        elif char == '?':
            msg += "O"
        elif char == '~':
            msg += "P"
        elif char == '`':
            msg += "Q"
        elif char == '|':
            msg += "R"
        elif char == '•':
            msg += "S"
        elif char == '√':
            msg += "T"
        elif char == '™':
            msg += "U"
        elif char == '÷':
            msg += "V"
        elif char == '×':
            msg += "W"
        elif char == '§':
            msg += "X"
        elif char == '∆':
            msg += "Y"
        elif char == '€':
            msg += "Z"
        elif char == '_':
            msg += " "
        else:
            msg += char 
            
    ent1.delete(0, END) 
    ent1.insert(END, msg) 

sub1 = Button(win, text="Submit", fg="white", bg="Green", font=("times", 15, "bold"), command=result1)
sub1.pack(pady=10)

def paste():
 paste_text = win.clipboard_get()
 ent1.delete(0, END) 
 ent1.insert(END,paste_text) 
    
pst = Button(win, text="Paste", fg="white", bg="blue", font=("times", 15, "bold"),command=paste)
pst.pack(pady=10)

def copy1():
    win.clipboard_clear()  
    win.clipboard_append(ent1.get())

cpy1 = Button(win, text="Copy", fg="white", bg="blue", font=("times", 15, "bold"),command=copy1)
cpy1.pack(pady=10)

def clear1():
 ent1.delete(0,END)

clr1 = Button(win, text="Clear", fg="white", bg="red", font=("times", 15, "bold"),command=clear1)
clr1.pack(pady=10)

def create():
 top = Toplevel(win)
 top.title("Create A Message")
 h = 1000
 w = 1000
 sh = win.winfo_screenheight()
 sw = win.winfo_screenwidth()
 x = (sw//2)-(w//2)
 y = (sh//2)-(h//2)
 #top.geometry(f'{w}x{h}+{x}+{y}')
 top.geometry("%dx%d+%d+%d" % (w,h,x,y))
	
 lbl = Label(top,text="Create Your Own Message",fg="white",bg="orange",font=("times",10,"bold"))
 lbl.pack(pady=10)
	
 lbl1 = Label(top,text="Select Your Sim",fg="white",bg="blue",font=("times",10,"bold"))
 lbl1.pack(pady=10)
	
 n = StringVar()
	
 cmt = ttk.Combobox(top,width=10,textvariable = n)
 cmt['values'] = ('Bsnl','Airtel','Jio','Vodophone')
 cmt.pack(pady=10)
	
 lbl2 = Label(top,text="Paste your msg",fg="white",bg="blue",font=("times",10,"bold"))
 lbl2.pack(pady=10)
	
 ent = Entry(top, fg="black", bg="white", font=("times", 10, "bold"))
 ent.pack(pady=10)
	
 airtel = 'Your Airtel Pack Has been going to end please recharge it for more details about plan " {} "'
 jio = 'Your Jio Pack Has been going to end please recharge it for more details about plan " {} "'
 bsnl = 'Your Bsnl Pack Has been going to end please recharge it for more details about plan " {} "'
 vodophone = 'Your Vodophone Pack Has been going to end please recharge it for more details about plan " {} "'
	
 def paste():
   ent1.delete(0, END) 
   paste_text = win.clipboard_get()
   ent.insert(END,paste_text) 
   message = airtel.format(ent.get())
   message1 = jio.format(ent.get())
   message2 = bsnl.format(ent.get())
   message3 = vodophone.format(ent.get())
   if cmt.get() == 'Airtel':
    ent1.insert(END,message)
   elif cmt.get() == 'Jio':
    ent1.insert(END,message1)
   elif cmt.get() == 'Bsnl':
    ent1.insert(END,message2)
   elif cmt.get() == 'Vodophone':
    ent1.insert(END,message3)
   else:
    ent1.insert(END,"Enter the coreect option")
	
 pst = Button(top, text="Paste", fg="white", bg="blue", font=("times", 5, "bold"),command=paste)
 pst.pack(pady=10)
	
 def clear():
  ent.delete(0,END)

 clr1 = Button(top, text="Clear", fg="white", bg="red", font=("times", 5, "bold"),command=clear)
 clr1.pack(pady=10)
	
 ent1 = Entry(top, fg="black", bg="white", font=("times", 10, "bold"))
 ent1.pack(pady=10)
	
 def copy1():
    win.clipboard_clear()  
    win.clipboard_append(ent1.get())
	
 cpy = Button(top,text="Copy",fg="white",bg="blue",font=("times",5,"bold"),command=copy1)
 cpy.pack()
	
 def clear1():
  ent1.delete(0,END)

 clr1 = Button(top, text="Clear", fg="white", bg="red", font=("times", 5, "bold"),command=clear1)
 clr1.pack(pady=10)
	

crt = Button(win,text="Create A Message",fg="white",bg="black",font=("times",15,"bold"),command=create)
crt.pack(pady=10)

win.mainloop()