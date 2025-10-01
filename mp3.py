import tkinter as tk
import os
import pygame as pg



#------------frame-----------------
frame=tk.Tk()
frame.title("Ehsan Song")
frame.geometry("600x400")
frame.resizable(0,0)


status = tk.StringVar()
pg.init()
pg.mixer.init()

#-----------------------------button function------------------
def playsong():
    showsongname.config(state="normal")
    showsongname.delete("1.0","end")
    showsongname.insert("1.0",playlist.get("active"))
    showsongname.config(state="disabled")
    status.set("playing")
    pg.mixer.music.load(playlist.get("active"))
    pg.mixer.music.play()

def stopsong():
    status.set("stopped")
    pg.mixer.music.stop()


def pausesong():
    status.set("paused")
    pg.mixer.music.pause()

def resumesong():
    status.set("resuming")
    pg.mixer.music.unpause()

#---------------------song playlist------------------------
songframe= tk.LabelFrame(frame,text="song play list",bg="black",fg="white",bd=5,font=("Arial",10))
songframe.place(x=0,y=0,width=600,height=230)


scrollbar = tk.Scrollbar(songframe,orient="vertical")
scrollber = tk.Scrollbar(songframe,orient="horizontal")
playlist = tk.Listbox(songframe,bg="silver",fg="black",font=("Arial",10),selectmode="single",
                      selectbackground="black",height=25,yscrollcommand=scrollbar.set,xscrollcommand=scrollber.set)


scrollbar.pack(fill="y",side="right")
scrollbar.config(command=playlist.yview)
scrollber.pack(fill="x",side="bottom")
scrollber.config(command=playlist.xview)
playlist.pack(fill="both",)
#----------track frame--------------

trackframe=tk.LabelFrame(frame,text="song track",bg="black",
                         fg="white",bd=5,font=("LilitaOne-Regular",10))
trackframe.place(x=0,y=219,width=600,height=90)
#-------------menu-----------------
showsongname=tk.Text(trackframe,bg="white",fg="red",width=55,height=1,state="disabled")
showsongname.grid(row=0,column=0,padx=20,pady=20)


show_status=tk.Label(trackframe,bg="white",fg="pink",width=10,height=1,textvariable=status)
show_status.grid(row=0,column=1)
#---------------------------------control panel----------------
ctrpanel=tk.LabelFrame(frame,text="control panel",bg="black",
                         fg="white",bd=5,font=("LilitaOne-Regular",10),padx=15 )
ctrpanel.place(x=0,y=309,width=600,height=90)


play_btn=tk.Button(ctrpanel,text="play",width=15,command=playsong)
play_btn.grid(row=0,column=0,padx=10,pady=20)


stp_btn=tk.Button(ctrpanel,text="stop",width=15,command=stopsong)
stp_btn.grid(row=0,column=1,padx=10,pady=20)


resume_btn=tk.Button(ctrpanel,text="resume",width=15,command=resumesong)
resume_btn.grid(row=0,column=2,padx=10,pady=20)


pause_btn=tk.Button(ctrpanel,text="pause",width=15,command=pausesong)
pause_btn.grid(row=0,column=3,padx=10,pady=20)


mysong=os.listdir()

for song in mysong:
    if ".mp3" in song:
        playlist.insert("end",song)

frame.mainloop()