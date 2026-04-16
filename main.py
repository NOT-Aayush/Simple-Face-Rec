import cv2
from simple_facerec import SimpleFacerec # credits to https://www.youtube.com/@pysource-com
import csv
from tkinter import *
from PIL import Image, ImageTk
import time

d1=open('D:\Sem2\python\project\data.txt','r')
data = csv.reader(d1)


window=Tk()
window.title("Biometric database")
window.geometry('1200x700')
window.config(bg='#4C534A')
window.minsize(width=1200,height=700)
window.maxsize(width=1200,height=700)
window.iconbitmap('D:\Sem2\python\project\imp_images\logo_D1i_icon.ico')


def homeb():
    up_frame.place_forget()
    card1.place_forget()
    f2.place_forget()
    home()

def datab():
    h0.place_forget()
    h1.place_forget()
    abtus.place_forget()
    abtus1.place_forget()
    data_frame()


def exits():
    window.destroy()

side_count=1

def side_bar():
    global side_count
    if side_count==0:
        side.place(x=0,y=62)
        side_count+=1
    elif side_count==1:
        side.place_forget()
        side_count-=1


def data_frame():
    global up_frame , card1 , f2, side_count

    side.place_forget()
    side_count-=1
    # DATA FRAME
    up_frame=Frame(f1 , width=1200 , height= 60 , bg='#494F47')
    up_frame.place(x=0 , y=0)

    up_frame_label=Label(up_frame,text="PERSON'S DATA ",fg='white',bg='#494F47',font=('',30))
    up_frame_label.place(x=450,y=5)

    databg=Image.open(r'D:\Sem2\python\project\imp_images\id.webp').resize((1200,700))
    databg_pic=ImageTk.PhotoImage(databg)
    databg_label=Label(f1,image=databg_pic)
    databg_label.photo = databg_pic
    databg_label.place(x=0,y=60)


    # IMAGE FRAME 
    
    person_image=Image.open('D:\Sem2\python\project\images\\'+i[0]+'.png').resize((200,200))
    personimage=ImageTk.PhotoImage(person_image)

    vit_image=Image.open(r'D:\Sem2\python\project\imp_images\vit.png').resize((80,73))
    vitlogo=ImageTk.PhotoImage(vit_image)
    
    card1=Frame(f1, width=700 , height= 400, bg='white',highlightbackground='black',highlightthickness=2)
    card1.place(x=250 , y=200 )

    up_info_frame=Frame(card1,bg='#264694', width=696, height=80,highlightbackground='black',highlightthickness=2)
    up_info_frame.place(x=0,y=0)
    up_info=Label(up_info_frame,text='VIT BHOPAL UNIVERSITY',font=('',25),bg='#264694',fg='white')
    up_info.place(x=180,y=0)
    up_info1=Label(up_info_frame,text='Kothri, Sehore , MP-466114',bg='#264694',fg='white')
    up_info1.place(x=300,y=50)

    vit=Label(up_info_frame,image=vitlogo)
    vit.photo = vitlogo
    vit.place(x=0,y=0)



    f2=Frame(card1 , width=200 , height= 200 , highlightbackground='#21303E', highlightthickness=3)
    f2.place(x=50 , y=100 )
    l1=Label(f2,image=personimage)
    l1.photo = personimage
    l1.pack()


    nm = Label(card1 , text="NAME",bg='white',font=('',15),fg='#3F423E')
    nm.place(x=320,y=110)

    t1= Label(card1 , text=":",bg='white',font=('',15),fg='#3F423E')
    t1.place(x=420,y=110)

    nm1 = Label(card1 , text=i[0],bg='white',font=('',15),fg='#3F423E')
    nm1.place(x=520,y=110)

    #REG NO
    rn = Label(card1 , text="REG NO.",bg='white',font=('',15),fg='#3F423E')
    rn.place(x=320,y=160)

    t2= Label(card1 , text=":",bg='white',font=('',15),fg='#3F423E')
    t2.place(x=420,y=160)

    rn1 = Label(card1 , text=i[1],bg='white',font=('',15),fg='#3F423E')
    rn1.place(x=520,y=160)

    #BRANCH
    bnch = Label(card1, text="BRANCH",bg='white',font=('',15),fg='#3F423E')
    bnch.place(x=320,y=210)
    
    t3= Label(card1 , text=":",bg='white',font=('',15),fg='#3F423E')
    t3.place(x=420,y=210)

    bnch1 = Label(card1 , text=i[2],bg='white',font=('',15),fg='#3F423E')
    bnch1.place(x=520,y=210)

    #YEAR
    yr = Label(card1 , text="YEAR",bg='white',font=('',15),fg='#3F423E')
    yr.place(x=320,y=260)
    t4= Label(card1 , text=":",bg='white',font=('',15),fg='#3F423E')
    t4.place(x=420,y=260)

    yr1 = Label(card1 , text=i[3],bg='white',font=('',15),fg='#3F423E')
    yr1.place(x=520,y=260)

    down_info_frame=Frame(card1,bg='#CA53B8', width=696, height=50)
    down_info_frame.place(x=0,y=346)
    down_info=Label(down_info_frame,text=i[4],font=('',30),bg='#CA53B8',fg='white')
    down_info.place(x=220,y=0)


# BASE FRAME

def home():
    lg1.destroy()

    global f1 , side , h1 ,h0 ,abtus , abtus1 , side_count

    f1=Frame(window , width=1200 , height=700 , border=0 ,relief= 'groove',bg='#F0F0F0')
    f1.place(x=0,y=0)

    # SIDE BAR

    side=Frame(window , width=75 , height = 700,bg='#3F423E', highlightbackground='#272926', highlightthickness=2)
    side.place(x=0,y=62)

    sideb=Image.open(r'D:\Sem2\python\project\imp_images\side.png').resize((35,35))
    side_bar_pic=ImageTk.PhotoImage(sideb)
    side_bar_label=Label(window,image=side_bar_pic)
    side_bar_label.photo = side_bar_pic

    eb2=Button(window, image=side_bar_pic , command=side_bar  , borderwidth=0 , width=72, height=60)
    eb2.place(x=1,y=0)

    home_button=Button(side,text='Home',width=10 , height=2 ,bg='#3F423E',fg='white' , font=('',9),relief='flat',borderwidth=0,highlightthickness=0 , command = homeb)
    home_button.pack()

    data_button=Button(side,text='Data',width=10 , height=2 ,bg='#3F423E',fg='white' , font=('',9),relief='flat',borderwidth=0,highlightthickness=0 , command=datab)
    data_button.pack()
    
    side.place_forget()
    side_count-=1

    h0=Label(f1,text='FACE SECURITY', font=('',50), bg='#F0F0F0',fg='#3F423E')
    h0.place(x=380,y=50)

    hpic=Image.open('D:\Sem2\python\project\imp_images\home.png').resize((200,200))
    hi1=ImageTk.PhotoImage(hpic)

    l1=Label(f1,image=hi1)
    l1.photo = hi1
    l1.place(x=540,y=200)

    h1=Frame(f1, width=1200 , height=300, bg='#3F423E')
    h1.place(x=0,y=450)

    text='''WE ARE FORTUNATE TO MAKE THIS PROJECT UNDER GUIDANCE OF MRS. D LAXMI .
    
    we are grateful for her encouragement, insightful suggestions, and mentorship.

    Also, We would like to express our appreciation to all those who have supported and contributed

    to the completion of this project. Their assistance, guidance, and encouragement have been invaluable.

    Only with our creative teamwork and hardwork , this project was successful '''

    abtus=Label(h1,text='ABOUT US', font=('',25) ,bg='#3F423E',fg='white')
    abtus.place(x=540 , y=0 )

    abtus1=Label(h1,text=text, font=('',10) ,bg='#3F423E',fg='white')
    abtus1.place(x=340 , y=50 )



def camera():
    global name ,i

    sfr= SimpleFacerec()
    sfr.load_encoding_images('D:\Sem2\python\project/images/')
    vid_cap = cv2.VideoCapture(0)
    
    i=[]
    c=0
    name=''
    while True:
        ret , vd = vid_cap.read()

        face_locations , face_names = sfr.detect_known_faces(vd)
        for face_loc , name in zip(face_locations,face_names):
            y1,x1,y2,x2 = face_loc[0],face_loc[1],face_loc[2],face_loc[3]
            #t,r,b,l

            cv2.putText(vd,name, (x2 +25 ,y2 + 30 ) , cv2.FONT_HERSHEY_COMPLEX, 1 ,(0,0,0),2)
            cv2.rectangle(vd, (x1,y1), (x2,y2 ), (0,200,) ,2)
       
        cv2.imshow("FACE IDENTIFICATION",vd)
        if cv2.waitKey(1) == 27:
            time.sleep(1)
            break
    
    if name != '' and name != 'Unknown':
        for j in data:

            if j[0] == name:                   
                i.append(j[0])
                i.append(j[1])
                i.append(j[2])
                i.append(j[3])
                i.append(j[4])
                c=1
            
    vid_cap.release()
    cv2.destroyAllWindows()

    if c==0 :

        lb1.place_forget()
        lb2.place_forget()
        
        not_verified=Label(lg2,text='NOT VERIFIED', font=('',40) ,bg='#F0F0F0',fg='black')
        not_verified.place(x=20,y=100)

        
        verify_pic=Image.open(r'D:\Sem2\python\project\imp_images\user.png').resize((150,150))
        verifypic=ImageTk.PhotoImage(verify_pic)
        verify_label=Label(lg2,image=verifypic)
        verify_label.photo = verifypic
        verify_label.place(x=140,y=180)

    

    elif c==1 :
        home()

    
def sign_up():
    signup.config(text='UNDER DEVELPOMENT')
    signup.update()
   
    time.sleep(2)

    signup.config(text='SIGN UP')
    signup.update()


def login():
    global lg1,lg2,lb1,lb2,b1,signup

    hmbg =  Image.open(r'D:\Sem2\python\project\imp_images\backimg1.jpg').resize((1200,700))
    hm1= ImageTk.PhotoImage(hmbg)
    

    lg1=Frame(window , width=1200 , height=700 , border=0 ,relief= 'raised',bg='#494F47')
    lg1.place(x=0,y=0)

    
    bg = Label(lg1,image=hm1)
    bg.photo=hm1
    bg.place(x=0,y=0)

    lg2=Frame(lg1, width=400 , height= 550, bg='#F0F0F0', highlightbackground='black' , highlightthickness=1)
    lg2.place(x=400 , y=100 )

    wlcm=Label(lg2,text='HELLO FACE', font=('',35) ,bg='black',fg='white',width=15)
    wlcm.place(x=0,y=0)
   

    lgpic1=Image.open(r'D:\Sem2\python\project\imp_images\avrt.png').resize((150,150))
    lp1=ImageTk.PhotoImage(lgpic1)
    lb1=Label(lg2,image=lp1,highlightbackground='black',highlightthickness=2, relief='raised')
    lb1.photo = lp1
    lb1.place(x=120,y=150)

    
    lgpic2=Image.open(r'D:\Sem2\python\project\imp_images\buttn.png').resize((200,200))
    lp2=ImageTk.PhotoImage(lgpic2)
    lb2=Label(lg2,image=lp2)
    lb2.photo = lp2

    b1=Button(lg2, image=lp2 , command= camera , borderwidth=0)
    b1.place(x=100,y=330)

    signup=Button(lg2,text='SIGN UP', font=('',15) ,bg='black',fg='white',width=37, command=sign_up)
    signup.place(x=0,y=515)

login()

window.mainloop()