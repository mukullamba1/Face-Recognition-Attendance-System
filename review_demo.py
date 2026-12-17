import tkinter
from tkinter import *
from tkinter import messagebox as mess
from tkinter import ttk
import tkinter.simpledialog as tsd
import os
import cv2
import csv
import numpy as np
from PIL import Image
import pandas as pd
import datetime
import time
import threading

# Functions===========================================================

# AskforQUIT
def on_closing():
    if mess.askyesno("Quit", "You are exiting window. Do you want to quit?"):
        window.destroy()

# Contact
def contact():
    mess._show(title="Contact Me", message="If you find anything weird or you need any help contact me on 'meetsuvariya@gmail.com'")

# About
def about():
    mess._show(title="About", message="This Attendance System is designed by Meet Suvariya")

# Clear button
def clear():
    txt.delete(0, 'end')
    txt2.delete(0, 'end')
    res = "1)Take Images  ===> 2)Save Profile"
    message1.configure(text=res)

# Check for correct Path
def assure_path_exists(path):
    dir = os.path.dirname(path)
    if not os.path.exists(dir):
        os.makedirs(dir)

# Check for haarcascade file
def check_haarcascadefile():
    exists = os.path.isfile("haarcascade_frontalface_default.xml")
    if exists:
        pass
    else:
        mess._show(title='File missing', message='haarcascade_frontalface_default.xml is missing. Please contact support.')
        window.destroy()

# Check the password for change the password
def save_pass():
    assure_path_exists("Pass_Train/")
    exists1 = os.path.isfile(os.path.join("Pass_Train", "pass.txt"))
    if exists1:
        try:
            with open(os.path.join("Pass_Train", "pass.txt"), "r") as tf:
                str_pass = tf.read()
        except Exception as e:
            mess._show(title='Error', message=f'Error reading password file: {str(e)}')
            return
    else:
        master.destroy()
        new_pas = tsd.askstring('Password not set', 'Please enter a new password below', show='*')
        if new_pas == None:
            mess._show(title='Null Password Entered', message='Password not set. Please try again!')
        else:
            try:
                with open(os.path.join("Pass_Train", "pass.txt"), "w") as tf:
                    tf.write(new_pas)
                mess._show(title='Password Registered!', message='New password was registered successfully!')
            except Exception as e:
                mess._show(title='Error', message=f'Error saving password: {str(e)}')
            return
    
    op = (old.get())
    newp = (new.get())
    nnewp = (nnew.get())
    
    if (op == str_pass):
        if(newp == nnewp):
            try:
                with open(os.path.join("Pass_Train", "pass.txt"), "w") as txf:
                    txf.write(newp)
                mess._show(title='Password Changed', message='Password changed successfully!!')
                master.destroy()
            except Exception as e:
                mess._show(title='Error', message=f'Error updating password: {str(e)}')
        else:
            mess._show(title='Error', message='Confirm new password again!!!')
            return
    else:
        mess._show(title='Wrong Password', message='Please enter correct old password.')
        return

# Change password
def change_pass():
    global master
    global old
    global new
    global nnew
    
    master = tkinter.Tk()
    master.geometry("400x160")
    master.resizable(False, False)
    master.title("Change Admin Password")
    master.configure(background="white")
    
    lbl4 = tkinter.Label(master, text='    Enter Old Password', bg='white', font=('times', 12, 'bold'))
    lbl4.place(x=10, y=10)
    old = tkinter.Entry(master, width=25, fg="black", relief='solid', font=('times', 12, 'bold'), show='*')
    old.place(x=180, y=10)
    
    lbl5 = tkinter.Label(master, text='   Enter New Password', bg='white', font=('times', 12, 'bold'))
    lbl5.place(x=10, y=45)
    new = tkinter.Entry(master, width=25, fg="black", relief='solid', font=('times', 12, 'bold'), show='*')
    new.place(x=180, y=45)
    
    lbl6 = tkinter.Label(master, text='Confirm New Password', bg='white', font=('times', 12, 'bold'))
    lbl6.place(x=10, y=80)
    nnew = tkinter.Entry(master, width=25, fg="black", relief='solid', font=('times', 12, 'bold'), show='*')
    nnew.place(x=180, y=80)
    
    cancel = tkinter.Button(master, text="Cancel", command=master.destroy, fg="white", bg="#13059c", height=1, width=25, activebackground="white", font=('times', 10, 'bold'))
    cancel.place(x=200, y=120)
    
    save1 = tkinter.Button(master, text="Save", command=save_pass, fg="black", bg="#00aeff", height=1, width=25, activebackground="white", font=('times', 10, 'bold'))
    save1.place(x=10, y=120)
    
    master.mainloop()

# Ask for password
def psw():
    assure_path_exists("Pass_Train/")
    exists1 = os.path.isfile(os.path.join("Pass_Train", "pass.txt"))
    if exists1:
        try:
            with open(os.path.join("Pass_Train", "pass.txt"), "r") as tf:
                str_pass = tf.read()
        except Exception as e:
            mess._show(title='Error', message=f'Error reading password file: {str(e)}')
            return
    else:
        new_pas = tsd.askstring('Old Password not found', 'Please enter a new password below', show='*')
        if new_pas == None:
            mess._show(title='No Password Entered', message='Password not set!! Please try again')
        else:
            try:
                with open(os.path.join("Pass_Train", "pass.txt"), "w") as tf:
                    tf.write(new_pas)
                mess._show(title='Password Registered', message='New password was registered successfully!!')
            except Exception as e:
                mess._show(title='Error', message=f'Error saving password: {str(e)}')
            return
            
    password = tsd.askstring('Password', 'Enter Password', show='*')
    if (password == str_pass):
        TrainImages()
    elif (password == None):
        pass
    else:
        mess._show(title='Wrong Password', message='You have entered wrong password')

# Take Images Function
def TakeImages():
    check_haarcascadefile()
    columns = ['SERIAL NO.', '', 'ID', '', 'NAME']
    assure_path_exists("StudentDetails/")
    assure_path_exists("TrainingImage/")
    serial = 0
    
    # Get ID and name from entry fields
    Id = (txt.get())
    name = (txt2.get())
    
    # Validate inputs
    if not Id:
        mess._show(title='Error', message='ID cannot be empty')
        return
    
    if not name:
        mess._show(title='Error', message='Name cannot be empty')
        return
    
    if not ((name.isalpha()) or (' ' in name)):
        mess._show(title='Error', message='Enter Correct name (only alphabets)')
        return
    
    # Get the next serial number
    try:
        exists = os.path.isfile(os.path.join("StudentDetails", "StudentDetails.csv"))
        if exists:
            with open(os.path.join("StudentDetails", "StudentDetails.csv"), 'r') as csvFile1:
                reader1 = csv.reader(csvFile1)
                for l in reader1:
                    serial = serial + 1
            serial = (serial // 2)
        else:
            with open(os.path.join("StudentDetails", "StudentDetails.csv"), 'a+') as csvFile1:
                writer = csv.writer(csvFile1)
                writer.writerow(columns)
                serial = 1
    except Exception as e:
        mess._show(title='Error', message=f'Error accessing CSV file: {str(e)}')
        return
        
    # Start image capture in a separate thread to prevent UI freezing
    t = threading.Thread(target=take_images_thread, args=(Id, name, serial))
    t.start()

def take_images_thread(Id, name, serial):
    try:
        # Initialize camera
        cam = cv2.VideoCapture(0)
        if not cam.isOpened():
            mess._show(title='Camera Error', message='Could not access the camera. Please check hardware.')
            return
            
        harcascadePath = "haarcascade_frontalface_default.xml"
        detector = cv2.CascadeClassifier(harcascadePath)
        sampleNum = 0
        
        while True:
            ret, img = cam.read()
            if not ret:
                mess._show(title='Camera Error', message='Camera read error. Please try again.')
                break
                
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = detector.detectMultiScale(gray, 1.05, 5)
            
            for (x, y, w, h) in faces:
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
                # incrementing sample number
                sampleNum = sampleNum + 1
                # saving the captured face in the dataset folder TrainingImage
                img_path = os.path.join("TrainingImage", f"{name}.{str(serial)}.{Id}.{str(sampleNum)}.jpg")
                cv2.imwrite(img_path, gray[y:y + h, x:x + w])
                # display the frame
                cv2.imshow('Taking Images', img)
                
            # wait for 100 milliseconds
            if cv2.waitKey(100) & 0xFF == ord('q'):
                break
            # break if the sample number is more than 100
            elif sampleNum > 100:
                break
                
        cam.release()
        cv2.destroyAllWindows()
        
        # Update student details in CSV
        try:
            row = [serial, '', Id, '', name]
            with open(os.path.join('StudentDetails', 'StudentDetails.csv'), 'a+') as csvFile:
                writer = csv.writer(csvFile)
                writer.writerow(row)
                
            # Update the message in the UI thread
            res = f"Images Taken for ID: {Id}"
            window.after(0, lambda: message1.configure(text=res))
            
            # Update the total registrations count
            update_registration_count()
            
        except Exception as e:
            mess._show(title='Error', message=f'Error updating student details: {str(e)}')
            
    except Exception as e:
        mess._show(title='Error', message=f'Error during image capture: {str(e)}')

# Train Images Function
def TrainImages():
    check_haarcascadefile()
    assure_path_exists("Pass_Train/")
    
    # Start training in a separate thread
    t = threading.Thread(target=train_images_thread)
    t.start()

def train_images_thread():
    try:
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        harcascadePath = "haarcascade_frontalface_default.xml"
        detector = cv2.CascadeClassifier(harcascadePath)
        
        faces, ID = getImagesAndLabels("TrainingImage")
        
        try:
            if len(faces) == 0:
                mess._show(title='No Faces', message='No faces found in the training images!')
                return
                
            recognizer.train(faces, np.array(ID))
            recognizer.save(os.path.join("Pass_Train", "Trainner.yml"))
            
            # Update UI in main thread
            window.after(0, lambda: message1.configure(text="Profile Saved Successfully"))
            if len(ID) > 0:
                window.after(0, lambda: message.configure(text=f'Total Registrations till now: {str(ID[0])}'))
                
        except Exception as e:
            mess._show(title='Training Error', message=f'Error during training: {str(e)}')
            
    except Exception as e:
        mess._show(title='Error', message=f'Error initializing face recognizer: {str(e)}')

# Get Images And Labels
def getImagesAndLabels(path):
    try:
        # Get all image paths
        imagePaths = [os.path.join(path, f) for f in os.listdir(path)]
        faces = []
        Ids = []
        
        # Loop through all image paths
        for imagePath in imagePaths:
            try:
                # Check if file is an image
                if not (imagePath.endswith('.jpg') or imagePath.endswith('.jpeg') or imagePath.endswith('.png')):
                    continue
                    
                # Load image and convert to grayscale
                pilImage = Image.open(imagePath).convert('L')
                imageNp = np.array(pilImage, 'uint8')
                
                # Get ID from filename
                id_parts = os.path.split(imagePath)[-1].split(".")
                if len(id_parts) >= 3:  # Ensure filename has enough parts
                    ID = int(id_parts[1])  # Get serial number as ID
                    
                    # Detect face in image
                    detector = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
                    faces_rect = detector.detectMultiScale(imageNp)
                    
                    # If face detected, add to training data
                    if len(faces_rect) > 0:
                        for (x, y, w, h) in faces_rect:
                            faces.append(imageNp[y:y + h, x:x + w])
                            Ids.append(ID)
                            
            except Exception as e:
                print(f"Error processing image {imagePath}: {str(e)}")
                
        return faces, Ids
        
    except Exception as e:
        mess._show(title='Error', message=f'Error getting training images: {str(e)}')
        return [], []

# Check if student is already marked for attendance
def is_already_marked(csv_path, student_id):
    if not os.path.exists(csv_path):
        return False
        
    try:
        with open(csv_path, 'r') as csvFile:
            reader = csv.reader(csvFile)
            for row in reader:
                if len(row) > 0 and row[0] == student_id:
                    return True
    except Exception as e:
        print(f"Error checking attendance: {str(e)}")
        
    return False

# Track Images Function
def TrackImages():
    check_haarcascadefile()
    assure_path_exists("Attendance/")
    assure_path_exists("StudentDetails/")
    
    # Clear existing treeview
    for k in tb.get_children():
        tb.delete(k)
    
    # Start tracking in a separate thread
    t = threading.Thread(target=track_images_thread)
    t.start()

def track_images_thread():
    try:
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        exists3 = os.path.isfile(os.path.join("Pass_Train", "Trainner.yml"))
        if exists3:
            recognizer.read(os.path.join("Pass_Train", "Trainner.yml"))
        else:
            mess._show(title='Data Missing', message='Please click on Save Profile to reset data!!')
            return
            
        harcascadePath = "haarcascade_frontalface_default.xml"
        faceCascade = cv2.CascadeClassifier(harcascadePath)
        
        cam = cv2.VideoCapture(0)
        if not cam.isOpened():
            mess._show(title='Camera Error', message='Could not access the camera. Please check hardware.')
            return
            
        font = cv2.FONT_HERSHEY_SIMPLEX
        col_names = ['Id', '', 'Name', '', 'Date', '', 'Time']
        
        # Load student details
        exists1 = os.path.isfile(os.path.join("StudentDetails", "StudentDetails.csv"))
        if exists1:
            df = pd.read_csv(os.path.join("StudentDetails", "StudentDetails.csv"))
        else:
            mess._show(title='Details Missing', message='Students details are missing, please check!')
            cam.release()
            cv2.destroyAllWindows()
            return
            
        # Initialize attendance list
        attendance_list = []
        
        while True:
            ret, im = cam.read()
            if not ret:
                mess._show(title='Camera Error', message='Camera read error. Please try again.')
                break
                
            gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
            faces = faceCascade.detectMultiScale(gray, 1.2, 5)
            
            for (x, y, w, h) in faces:
                cv2.rectangle(im, (x, y), (x + w, y + h), (255, 0, 0), 2)
                serial, conf = recognizer.predict(gray[y:y + h, x:x + w])
                
                if conf < 50:  # Good recognition
                    ts = time.time()
                    date = datetime.datetime.fromtimestamp(ts).strftime('%d-%m-%Y')
                    timeStamp = datetime.datetime.fromtimestamp(ts).strftime('%H:%M:%S')
                    
                    try:
                        # Get student name and ID
                        aa = df.loc[df['SERIAL NO.'] == serial]['NAME'].values
                        ID = df.loc[df['SERIAL NO.'] == serial]['ID'].values
                        ID = str(ID)
                        ID = ID[1:-1]
                        bb = str(aa)
                        bb = bb[2:-2]
                        
                        # Create attendance record
                        attendance = [str(ID), '', bb, '', str(date), '', str(timeStamp)]
                        
                        # Add to list if not already marked
                        attendance_path = os.path.join("Attendance", f"Attendance_{date}.csv")
                        if not is_already_marked(attendance_path, str(ID)):
                            attendance_list.append(attendance)
                    except Exception as e:
                        print(f"Error processing recognition result: {str(e)}")
                        
                else:
                    # Unknown face
                    Id = 'Unknown'
                    bb = str(Id)
                    
                cv2.putText(im, str(bb), (x, y + h), font, 1, (0, 251, 255), 2)
                
            cv2.imshow('Taking Attendance', im)
            if (cv2.waitKey(1) == ord('q')):
                break
                
        # Release camera and close windows
        cam.release()
        cv2.destroyAllWindows()
        
        # Write attendance to CSV and update UI
        if attendance_list:
            ts = time.time()
            date = datetime.datetime.fromtimestamp(ts).strftime('%d-%m-%Y')
            attendance_path = os.path.join("Attendance", f"Attendance_{date}.csv")
            
            try:
                # Write to CSV
                exists = os.path.isfile(attendance_path)
                if exists:
                    with open(attendance_path, 'a+') as csvFile1:
                        writer = csv.writer(csvFile1)
                        for attend in attendance_list:
                            writer.writerow(attend)
                else:
                    with open(attendance_path, 'a+') as csvFile1:
                        writer = csv.writer(csvFile1)
                        writer.writerow(col_names)
                        for attend in attendance_list:
                            writer.writerow(attend)
                            
                # Update UI with attendance data
                window.after(0, lambda: update_attendance_ui(attendance_path))
                
            except Exception as e:
                mess._show(title='Error', message=f'Error writing attendance: {str(e)}')
                
    except Exception as e:
        mess._show(title='Error', message=f'Error in attendance tracking: {str(e)}')

# Update attendance UI
def update_attendance_ui(attendance_path):
    try:
        # Clear existing treeview
        for k in tb.get_children():
            tb.delete(k)
            
        # Read attendance file and populate treeview
        with open(attendance_path, 'r') as csvFile1:
            reader1 = csv.reader(csvFile1)
            i = 0
            for lines in reader1:
                i = i + 1
                if (i > 1):  # Skip header
                    if (i % 2 != 0):  # Skip every other line (empty line)
                        iidd = str(lines[0]) + '   '
                        tb.insert('', 0, text=iidd, values=(str(lines[2]), str(lines[4]), str(lines[6])))
                        
    except Exception as e:
        mess._show(title='Error', message=f'Error updating attendance display: {str(e)}')

# Update registration count
def update_registration_count():
    try:
        res = 0
        exists = os.path.isfile(os.path.join("StudentDetails", "StudentDetails.csv"))
        if exists:
            with open(os.path.join("StudentDetails", "StudentDetails.csv"), 'r') as csvFile1:
                reader1 = csv.reader(csvFile1)
                for l in reader1:
                    res = res + 1
            res = (res // 2) - 1
            if res < 0:
                res = 0
        message.configure(text=f'Total Registrations: {str(res)}')
    except Exception as e:
        print(f"Error updating registration count: {str(e)}")

# Front End===========================================================

window = tkinter.Tk()
window.title("Face Recognition Based Attendance System")
window.geometry("1280x720")
window.resizable(True, True)
window.configure(background='#355454')

# Help menubar----------------------------------------------
menubar = Menu(window)
help = Menu(menubar, tearoff=0)
help.add_command(label="Change Password!", command=change_pass)
help.add_command(label="Contact Us", command=contact)
help.add_separator()
help.add_command(label="Exit", command=on_closing)
menubar.add_cascade(label="Help", menu=help)

# Add ABOUT label to menubar-------------------------------
menubar.add_command(label="About", command=about)

# This line will attach our menu to window
window.config(menu=menubar)

# Main window------------------------------------------------
message3 = tkinter.Label(window, text="Face Recognition Based Attendance System", fg="white", bg="#355454", width=60, height=1, font=('times', 29, 'bold'))
message3.place(x=10, y=10, relwidth=1)

# Frames-------------------------------------------------
frame1 = tkinter.Frame(window, bg="white")
frame1.place(relx=0.11, rely=0.15, relwidth=0.39, relheight=0.80)

frame2 = tkinter.Frame(window, bg="white")
frame2.place(relx=0.51, rely=0.15, relwidth=0.39, relheight=0.80)

# Frame header
fr_head1 = tkinter.Label(frame1, text="Register New Student", fg="white", bg="black", font=('times', 17, 'bold'))
fr_head1.place(x=0, y=0, relwidth=1)

fr_head2 = tkinter.Label(frame2, text="Mark Student's attendance", fg="white", bg="black", font=('times', 17, 'bold'))
fr_head2.place(x=0, y=0, relwidth=1)

# Registration frame
lbl = tkinter.Label(frame1, text="Enter ID", width=20, height=1, fg="black", bg="white", font=('times', 17, 'bold'))
lbl.place(x=0, y=55)

txt = tkinter.Entry(frame1, width=32, fg="black", bg="#e1f2f2", highlightcolor="#00aeff", highlightthickness=3, font=('times', 15, 'bold'))
txt.place(x=55, y=88, relwidth=0.75)

lbl2 = tkinter.Label(frame1, text="Enter Name", width=20, fg="black", bg="white", font=('times', 17, 'bold'))
lbl2.place(x=0, y=140)

txt2 = tkinter.Entry(frame1, width=32, fg="black", bg="#e1f2f2", highlightcolor="#00aeff", highlightthickness=3, font=('times', 15, 'bold'))
txt2.place(x=55, y=173, relwidth=0.75)

message0 = tkinter.Label(frame1, text="Follow the steps...", bg="white", fg="black", width=39, height=1, font=('times', 16, 'bold'))
message0.place(x=7, y=275)

message1 = tkinter.Label(frame1, text="1)Take Images  ===> 2)Save Profile", bg="white", fg="black", width=39, height=1, activebackground="yellow", font=('times', 15, 'bold'))
message1.place(x=7, y=300)

message = tkinter.Label(frame1, text="", bg="white", fg="black", width=39, height=1, activebackground="yellow", font=('times', 16, 'bold'))
message.place(x=7, y=500)

# Attendance frame
lbl3 = tkinter.Label(frame2, text="Attendance Table", width=20, fg="black", bg="white", height=1, font=('times', 17, 'bold'))
lbl3.place(x=100, y=115)

# BUTTONS----------------------------------------------
clearButton = tkinter.Button(frame1, text="Clear", command=clear, fg="white", bg="#13059c", width=11, activebackground="white", font=('times', 12, 'bold'))
clearButton.place(x=55, y=230, relwidth=0.29)

takeImg = tkinter.Button(frame1, text="Take Images", command=TakeImages, fg="black", bg="#00aeff", width=34, height=1, activebackground="white", font=('times', 16, 'bold'))
takeImg.place(x=30, y=350, relwidth=0.89)

trainImg = tkinter.Button(frame1, text="Save Profile", command=psw, fg="black", bg="#00aeff", width=34, height=1, activebackground="white", font=('times', 16, 'bold'))
trainImg.place(x=30, y=430, relwidth=0.89)

trackImg = tkinter.Button(frame2, text="Take Attendance", command=TrackImages, fg="black", bg="#00aeff", height=1, activebackground="white", font=('times', 16, 'bold'))
trackImg.place(x=30, y=60, relwidth=0.89)

quitWindow = tkinter.Button(frame2, text="Quit", command=window.destroy, fg="white", bg="#13059c", width=35, height=1, activebackground="white", font=('times', 16, 'bold'))
quitWindow.place(x=30, y=450, relwidth=0.89)

# Attendance table----------------------------
style = ttk.Style()
style.configure("mystyle.Treeview", highlightthickness=0, bd=0, font=('Calibri', 11))  # Modify the font of the body
style.configure("mystyle.Treeview.Heading", font=('times', 13, 'bold'))  # Modify the font of the headings
style.layout("mystyle.Treeview", [('mystyle.Treeview.treearea', {'sticky': 'nswe'})])  # Remove the borders

tb = ttk.Treeview(frame2, height=13, columns=('name', 'date', 'time'), style="mystyle.Treeview")
tb.column('#0', width=82)
tb.column('name', width=130)
tb.column('date', width=133)
tb.column('time', width=133)
tb.grid(row=2, column=0, padx=(0, 0), pady=(150, 0), columnspan=4)
tb.heading('#0', text='ID')
tb.heading('name', text='NAME')
tb.heading('date', text='DATE')
tb.heading('time', text='TIME')

# SCROLLBAR--------------------------------------------------
scroll = ttk.Scrollbar(frame2, orient='vertical', command=tb.yview)
scroll.grid(row=2, column=4, padx=(0, 100), pady=(150, 0), sticky='ns')
tb.configure(yscrollcommand=scroll.set)

# Initialize registration count
update_registration_count()

# Closing lines------------------------------------------------
window.protocol("WM_DELETE_WINDOW", on_closing)
window.mainloop()