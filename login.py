import os , tkinter as tk
from cryptography.fernet import Fernet 
from PIL import Image,ImageTk
root = tk.Tk()
if not(os.path.exists("login")):
    os.mkdir("login")

def master_key():
    key = Fernet.generate_key()
    os.chdir("login")
    if not(os.path.exists("mas_key.key")):
        with open ("mas_key.key" ,"wb")as f:
            f.write(key)
    else :
        with open("mas_key.key" , "rb") as f :
            key = f.read()
    return key

cipher = Fernet(master_key())

def add_user(name,pas):
    ans = 0
    if f"{name}.key" in os.listdir():
        ans = False
    else :
        token =  cipher.encrypt(pas.encode())
        with open (f"{name}.key","wb") as f:
            f.write(token)
        ans = True
    return ans

def del_user(name):
    if f"{name}.key" in os.listdir():
        os.remove(f"{name}.key")
        return True
    else :
        return False

def check_pas(name,pas):
    if f"{name}.key" in os.listdir():
        with open(f"{name}.key", "rb") as f :
            token = f.read()
            passw = cipher.decrypt(token).decode()
            if passw == pas :
                return True
            else :
                return False

def wid_des():
    for widgets in root.winfo_children():
        widgets.destroy()
    
def lab_pal(text,padx,pady,size):
    log = tk.Label(root,text=text,font=("Arial",size),bd=0,highlightthickness=0,relief="flat",bg="white",fg="black")
    log.place(y=pady,x=padx)
def lab_pack(text,padx,pady,size):
    log = tk.Label(root,text=text,font=("Arial",size),bd=0,highlightthickness=0,relief="flat",bg="white",fg="black")
    log.pack(pady=pady,padx=padx)
def btn(text,x,y,size,cmd):
    btn = tk.Button(root,text=text,font=("Arial",size), command=cmd,bd=0,highlightthickness=0,relief="flat",bg="grey",fg="black")
    btn.place(x=x,y=y)

def srt():
    root.destroy()
    os.system("") #enter your app file command 
    
def entry_box(x,y):
    en =tk.Entry(root,width=20,font=("Courier",18),bd=0,highlightthickness=0,relief="flat",bg="grey",fg="black")
    en.place(x=x,y=y)
    return en
def entry_pass(x,y):
    en =tk.Entry(root,width=20,font=("Courier",18),show="*",bd=0,highlightthickness=0,relief="flat",bg="grey",fg="black")
    en.place(x=x,y=y)
    return en
 
username = None
password =None
def get_data1():
    global username , password
    username = entry1.get()
    password = entry2.get()
    login()
def get_data2():
    global username , password
    username = entry1.get()
    password = entry2.get()
    signin()

def entry_login():
    lab_pal("Username : ",300,150,16)
    lab_pal("Password : ",300,200,16)
    global entry1 ,entry2
    entry1 = entry_box(450,150)
    entry2 = entry_pass(450,200)
    btn("Login",370,300,24,get_data1)
    btn("Signin",500,300,24,lambda : entry_sigin())

def entry_sigin():
    wid_des()
    lab_pack("SIGNIN",0,0,30)
    lab_pal("Username : ",300,150,16)
    lab_pal("Password : ",300,200,16)
    global entry1 ,entry2
    entry1 = entry_box(450,150)
    entry2 = entry_pass(450,200)
    btn("Create",370,300,24,get_data2)

def signin():
    if add_user(username,password) == True:
        wid_des()
        lab_pal("User Created",400,150,22)
        btn("Start Game",400,500,22,srt)
    else :
        lab_pal("Username exists",400,400,22)

def login():
    if check_pas(username,password)==True:
        wid_des()
        lab_pal("Login Successful",400,150,22)
        btn("Start Game",400,500,22,srt)
    else:
        lab_pal("Login Unsuccessful",400,400,22)
        

def win():
    os.chdir("..")
    img = Image.open("bg.png")#add a image for background along with pyhton file
    img = img.resize((1000,600))
    bg = ImageTk.PhotoImage(img)
    bg_lab = tk.Label(root,image=bg)
    bg_lab.place(relheight=1,relwidth=1)
    root.title("Login Page")
    root.geometry("1000x600")
    lab_pack("LOGIN",0,0,30)
    lab_pal("USername : ",300,150,16)
    lab_pal("Password : ",300,200,16)
    entry_login()
    root.mainloop()
    return 

win()






