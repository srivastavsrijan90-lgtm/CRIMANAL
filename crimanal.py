from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import mysql.connector
from tkinter import messagebox

class criminal:
    def __init__(self, root):
        
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("CRIMINAL MANAGEMENT SYSTEM")
        
        
        #variables
        self.var_case_id=StringVar()
        self.case_no=StringVar()
        self.criminal_name=StringVar()
        self.criminal_nickname=StringVar()
        self.arrest_date=StringVar()
        self.crime_date=StringVar()
        self.address=StringVar()
        self.occupation=StringVar()
        self.birth_mark=StringVar()
        self.crime_type=StringVar()
        self.father_name=StringVar()
        self.city=StringVar()
        self.age=StringVar()
        self.gender=StringVar()
        self.most_wanted=StringVar()
        
        
        

        lbl_title = Label(
            self.root,
            text="CRIMINAL MANAGEMENT SYSTEM SOFTWARE",
            font=("times new roman",30,"bold"),
            bg="black",
            fg="white"
        )
        lbl_title.place(x=0,y=0,width=1530,height=65)
        
        # ncr logo 
        img_logo = Image.open("image/p.jpg")
        img_logo = img_logo.resize((60,60), Image.LANCZOS)

        self.photo_logo = ImageTk.PhotoImage(img_logo)

        self.logo = Label(self.root, image=self.photo_logo)
        self.logo.place(x=90,y=5,width=60,height=60)
        
        
        #Img_Frame
        
        
        img_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        img_frame.place(x=0, y=67, width=1530, height=130)
        
        
        #picture1

        img1 = Image.open("image/police.jpg")
        img1 = img1.resize((505,130), Image.LANCZOS)

        self.photo1 = ImageTk.PhotoImage(img1)

        self.img_1 = Label(img_frame, image=self.photo1)
        self.img_1.place(x=0, y=0, width=505, height=130)
        
        #picture2
        
        img2 = Image.open("image/download.jpg")
        img2 = img2.resize((505,130), Image.LANCZOS)

        self.photo2 = ImageTk.PhotoImage(img1)

        self.img_2 = Label(img_frame, image=self.photo1)
        self.img_2.place(x=505, y=0, width=505, height=130)
        
        #picture3
        
        img3 = Image.open("image/p.jpg")
        img3 = img3.resize((505,130), Image.LANCZOS)

        self.photo3 = ImageTk.PhotoImage(img1)

        self.img_3 = Label(img_frame, image=self.photo1)
        self.img_3.place(x=1010, y=0, width=505, height=130)
        
        #big frame
        Main_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        Main_frame.place(x=10,y=200,width=1480,height=480)
        
        
        #criminal frame
        upper_frame = LabelFrame(Main_frame, bd=2, relief=RIDGE,text="CRIMINAL INFORMATION",
            font=("times new roman",10,"bold"),fg="Red", bg="white")
        upper_frame.place(x=5,y=5,width=1450,height=210)
         #labels entry
         
         #case id
        caseid=Label(upper_frame,text='Case Id:', font=("arial",10,"bold"), bg="white")
        caseid.grid(row=0,column=0,padx=2,sticky=W)
        
        caseentry = ttk.Entry(upper_frame, textvariable=self.var_case_id, width=22)
        caseentry.grid(row=0,column=1,padx=2,sticky=W)
        
        
        #case no
        caseid=Label(upper_frame,text='Case No:', font=("arial",10,"bold"), bg="white")
        caseid.grid(row=0,column=2,padx=10,sticky=W)
        
        caseentry=ttk.Entry(upper_frame,textvariable=self.case_no,width=22,font=("arial",10,"bold"))
        caseentry.grid(row=0,column=3,padx=2,sticky=W)
        
        #crimanal name
        caseid=Label(upper_frame,text='Criminal Name:', font=("arial",10,"bold"), bg="white")
        caseid.grid(row=0,column=4,padx=10,sticky=W)
        
        caseentry=ttk.Entry(upper_frame,textvariable=self.criminal_name,width=22,font=("arial",10,"bold"))
        caseentry.grid(row=0,column=5,padx=2,sticky=W)
        
        #Crimanal nickname
        caseid=Label(upper_frame,text='Nick Name:', font=("arial",10,"bold"), bg="white")
        caseid.grid(row=1,column=0,padx=2,sticky=W,pady=7)
        
        caseentry=ttk.Entry(upper_frame,textvariable=self.criminal_nickname,width=22,font=("arial",10,"bold"))
        caseentry.grid(row=1,column=1,padx=2,sticky=W,pady=7)
        
        #Arrest Date
        caseid=Label(upper_frame,text='Arrest Date:', font=("arial",10,"bold"), bg="white")
        caseid.grid(row=1,column=2,padx=10,sticky=W,pady=7)
        
        caseentry=ttk.Entry(upper_frame,textvariable=self.arrest_date,width=22,font=("arial",10,"bold"))
        caseentry.grid(row=1,column=3,padx=2,sticky=W,pady=7)
        
        
        #crime  date
        caseid=Label(upper_frame,text='Crime Date:', font=("arial",10,"bold"), bg="white")
        caseid.grid(row=1,column=4,padx=10,sticky=W,pady=7)
        
        caseentry=ttk.Entry(upper_frame,textvariable=self.crime_date,width=22,font=("arial",10,"bold"))
        caseentry.grid(row=1,column=5,padx=2,sticky=W,pady=7)
        
        
        #address
        caseid=Label(upper_frame,text='Address:', font=("arial",10,"bold"), bg="white")
        caseid.grid(row=2,column=0,padx=2,sticky=W,pady=7)
        
        caseentry=ttk.Entry(upper_frame,textvariable=self.address,width=22,font=("arial",10,"bold"))
        caseentry.grid(row=2,column=1,padx=2,sticky=W,pady=7)
        
        #occupation
        caseid=Label(upper_frame,text='Occupation:', font=("arial",10,"bold"), bg="white")
        caseid.grid(row=2,column=2,padx=10,sticky=W,pady=7)
        
        caseentry=ttk.Entry(upper_frame,textvariable=self.occupation,width=22,font=("arial",10,"bold"))
        caseentry.grid(row=2,column=3,padx=2,sticky=W,pady=7)
        
        #birth mark
        caseid=Label(upper_frame,text='Birth Mark:', font=("arial",10,"bold"), bg="white")
        caseid.grid(row=2,column=4,padx=10,sticky=W,pady=7)
        
        caseentry=ttk.Entry(upper_frame,textvariable=self.birth_mark,width=22,font=("arial",10,"bold"))
        caseentry.grid(row=2,column=5,padx=2,sticky=W,pady=7)
        
        #crime type
        caseid=Label(upper_frame,text='Crime Type:', font=("arial",10,"bold"), bg="white")
        caseid.grid(row=3,column=0,padx=2,sticky=W,pady=7)
        
        caseentry=ttk.Entry(upper_frame,textvariable=self.crime_type,width=22,font=("arial",10,"bold"))
        caseentry.grid(row=3,column=1,padx=2,sticky=W,pady=7)
        
        #father Name
        caseid=Label(upper_frame,text='Father Name:', font=("arial",10,"bold"), bg="white")
        caseid.grid(row=3,column=2,padx=10,sticky=W,pady=7)
        
        caseentry=ttk.Entry(upper_frame,textvariable=self.father_name,width=22,font=("arial",10,"bold"))
        caseentry.grid(row=3,column=3,padx=2,sticky=W,pady=7)
        
        #age
        caseid=Label(upper_frame,text='Age:', font=("arial",10,"bold"), bg="white")
        caseid.grid(row=4,column=0,padx=2,sticky=W,pady=7)
        
        caseentry=ttk.Entry(upper_frame,textvariable=self.age,width=22,font=("arial",10,"bold"))
        caseentry.grid(row=4,column=1,padx=2,sticky=W,pady=7)
        
        #gender
        caseid=Label(upper_frame,text='City:', font=("arial",10,"bold"), bg="white")
        caseid.grid(row=4,column=2,padx=10,sticky=W,pady=7)
        
        caseentry=ttk.Entry(upper_frame,textvariable=self.city,width=22,font=("arial",10,"bold"))
        caseentry.grid(row=4,column=3,padx=2,sticky=W,pady=7)
        
        #Most Wanted
        caseid=Label(upper_frame,text='Most Wanted:', font=("arial",10,"bold"), bg="white")
        caseid.grid(row=3,column=4,padx=10,sticky=W,pady=7)
        
        radio_frame_wanted = Frame(upper_frame, bd=2, relief=RIDGE, bg="white")
        radio_frame_wanted.place(x=657, y=100, width=167, height=25)
        
        self.var_radio = StringVar()
        
        self.var_radio = StringVar()

        Yes = Radiobutton(
            radio_frame_wanted,
            text="Yes",
            variable=self.var_radio,
            value="Yes",
            font=("arial",8,"bold"),
            bg="white"
        )
        Yes.grid(row=0, column=0, pady=1, padx=5, sticky=W)
        
        No = Radiobutton(
            radio_frame_wanted,
            text="No",
            variable=self.var_radio,
            value="No",
            font=("arial",8,"bold"),
            bg="white"
        )
        No.grid(row=0, column=1, pady=1, padx=5, sticky=W)
        
        #gender
        caseid=Label(upper_frame,text='Gender:', font=("arial",10,"bold"), bg="white")
        caseid.grid(row=4,column=4,padx=10,sticky=W,pady=7)
        
        #radio button gender
        radio_frame_gender=Frame(upper_frame,bd=2,relief=RIDGE,bg='White')
        radio_frame_gender.place(x=657,y=138,width=167,height=25)
        
        male=Radiobutton(radio_frame_gender,variable=self.gender,text='Male',value='male',font=("arial",8,"bold"),bg='white')
        male.grid(row=0,column=0,pady=1,padx=5,sticky=W)
        female=Radiobutton(radio_frame_gender,variable=self.gender,text='Female',value='Female',font=("arial",8,"bold"),bg='white')
        female.grid(row=0,column=1,pady=1,padx=5,sticky=W)
        
        #buttons frame
        button_Frame = Frame(upper_frame,bd=2,relief=RIDGE,bg='white')
        button_Frame.place(x=840,y=3,width=130,height=170)
        
        # Save button
        btn_add = Button(button_Frame,command=self.add_data,text="Save",font=("arial",10,"bold"),
                         width=12,bg="blue",fg="white")
        btn_add.grid(row=0,padx=5,pady=5)

        # Update button
        btn_update = Button(button_Frame,command=self.update_data,text="Update",font=("arial",10,"bold"),
                            width=12,bg="green",fg="white")
        btn_update.grid(row=1,padx=5,pady=5)

        # Delete button
        btn_delete = Button(button_Frame,command=self.delete_data,text="Delete",font=("arial",10,"bold"),
                            width=12,bg="black",fg="white")
        btn_delete.grid(row=2,padx=5,pady=5)

        # Clear button
        btn_clear = Button(button_Frame,command=self.clear_data,text="Clear",font=("arial",10,"bold"),
                           width=12,bg="orange",fg="white")
        btn_clear.grid(row=3,padx=5,pady=5)
        
        # background right side image
        imgcrime = Image.open("image/download.jpg")
        imgcrime = imgcrime.resize((340,250), Image.LANCZOS)

        self.photocrime = ImageTk.PhotoImage(imgcrime)

        self.img_crime = Label(upper_frame, image=self.photocrime)
        self.img_crime.place(x=1000, y=0, width=340, height=250)       
        
        
        
        
        
         
        
        
        
        
        
        
        
        #down frame
        down_frame = LabelFrame(Main_frame, bd=2, relief=RIDGE,text="CRIMINAL INFORMATION TABLE",
            font=("times new roman",10,"bold"),fg="Red", bg="white")
        down_frame.place(x=5,y=225,width=1450,height=230)
        
        table_frame=Frame(down_frame,bd=2,relief=RIDGE)
        table_frame.place(x=0,y=60,width=1460,height=210)
        
        #scroll bar
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)
        
        self.criminal_table = ttk.Treeview(table_frame,columns=('1','2','3','4','5','6','7','8','9','10','11','12','13','14','15'),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=BOTTOM,fill=Y)
        
        scroll_x.config(command=self.criminal_table.xview)
        scroll_y.config(command=self.criminal_table.yview)
        
        
        self.criminal_table.heading('1',text='CaseId')
        self.criminal_table.heading('2',text='CrimeNo')
        self.criminal_table.heading('3',text='Crimanal Name')
        self.criminal_table.heading('4',text='Nick Name')
        self.criminal_table.heading('5',text='Arrestdate')
        self.criminal_table.heading('6',text='CrimeDate')
        self.criminal_table.heading('7',text='Address')
        self.criminal_table.heading('8',text='City')
        self.criminal_table.heading('9',text='Age')
        self.criminal_table.heading('10',text='Occupation')
        self.criminal_table.heading('11',text='Birth Mark')
        self.criminal_table.heading('12',text='Crime Type')
        self.criminal_table.heading('13',text='Father Name')
        self.criminal_table.heading('14',text='Gender')
        self.criminal_table.heading('15',text='Wanted')
        
        self.criminal_table['show']='headings'
        
        
        self.criminal_table.pack(fill=BOTH,expand=1)
        
        self.criminal_table.bind("<ButtonRelease>",self.get_cursor)
        self.fetch_data()
        
        
        
        
 
                
                
                
                       
        
        
        
        
        
        
        
        
        
        #search frame
        search_frame = LabelFrame(down_frame, bd=2, relief=RIDGE,text="CRIMINAL CRIMANAL RECORD",
            font=("times new roman",10,"bold"),fg="Red", bg="white")
        search_frame.place(x=5,y=0,width=1440,height=60)
        
        
        Search_bar=Label(search_frame,text='Search Bar:', font=("arial",10,"bold"), bg="Red",fg='white')
        Search_bar.grid(row=0,column=0,padx=2,sticky=W)
        
        # variable define
        
        self.var_com_search=StringVar()
        combo_search_bok=ttk.Combobox(search_frame,textvariable=self.var_com_search,font=("arial",10,"bold"),width=14,state='readonly')
        combo_search_bok['value']=('Select Option','Case_id','Criminal_No')
        combo_search_bok.current(0)
        combo_search_bok.grid(row=0,column=1,padx=5,sticky=W)
        
        self.var_search=StringVar()
        search_txt=ttk.Entry(search_frame,textvariable=self.var_search,width=18,font=("arial",10,"bold"))
        search_txt.grid(row=0,column=2,padx=10,sticky=W)
        
        
        
        
        
        # search button
        btn_search = Button(search_frame,command=self.search_data,text="Search",font=("arial",10,"bold"),
                         width=12,bg="blue",fg="white")
        btn_search.grid(row=0,column=3,padx=5,pady=5)

        # show all button
        btn_all = Button(search_frame,command=self.fetch_data,text="Show all",font=("arial",10,"bold"),
                            width=12,bg="green",fg="white")
        btn_all.grid(row=0,padx=5,pady=5,column=4)
        
        
        crimeagency = Label(search_frame,font=("arial",30,"bold"),text='NATIONAL CRIME AGENCY',bg='White',fg='crimson')
        crimeagency.grid(row=0,column=5,sticky=W,padx=60,pady=2)
        
        #add function
        
        
    def add_data(self):
        if self.var_case_id.get()=="":
                messagebox.showerror('Error','ALL FIELDS ARE REQUIRED',parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host='localhost',username='root',password="123456",database='management') 
                my_cursor=conn.cursor()
                
                my_cursor.execute(
               'insert into criminal values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)',
               (
                    self.var_case_id.get(),
                    self.case_no.get(),
                    self.criminal_name.get(),
                    self.criminal_nickname.get(),
                    self.arrest_date.get(),
                    self.crime_date.get(),
                    self.address.get(),
                    self.city.get(),
                    self.age.get(),
                    self.occupation.get(),
                    self.birth_mark.get(),
                    self.crime_type.get(),
                    self.father_name.get(),
                    self.gender.get(),
                    self.var_radio.get()      # ✅ FIX (MOST IMPORTANT)
               )
               )
                
                
                conn.commit()
                self.fetch_data()
                self.clear_data()
                conn.close()
                messagebox.showinfo('Succes','Criminal record has beeen safe succesfully added')
            except Exception as es:
                messagebox.showerror('Error',f'Due to{str(es)}') 
                
                  
                
    # fetch data
    def fetch_data(self):
        conn=mysql.connector.connect(host='localhost',username='root',password='123456',database='management')  
        my_cursor=conn.cursor()  
        my_cursor.execute('select * from criminal')  
        data =my_cursor.fetchall()
        if len(data)!=0:
            self.criminal_table.delete(*self.criminal_table.get_children())
            for i in data:
                self.criminal_table.insert('',END,values=i)
        conn.commit()
        conn.close() 
        
        
        
    #get cursor
    def get_cursor(self,event=""):
        cursor_row=self.criminal_table.focus()
        content=self.criminal_table.item(cursor_row)
        data=content['values']
        
        
        self.var_case_id.set(data[0]),
        self.case_no.set(data[1]),
        self.criminal_name.set(data[2]),
        self.criminal_nickname.set(data[3]),
        self.arrest_date.set(data[4]),
        self.crime_date.set(data[5]),
        self.address.set(data[6]),
        self.city.set(data[7]),
        self.age.set(data[8]),
        self.occupation.set(data[9]),
        self.birth_mark.set(data[10]),
        self.crime_type.set(data[11]),
        self.father_name.set(data[12]),
        self.gender.set(data[13]),
        self.var_radio.set(data[14])
        
        
        
        
    def update_data(self):
        if self.var_case_id.get() == "":
            messagebox.showerror('Error','ALL FIELDS ARE REQUIRED', parent=self.root)
        else:
            conn = None   # ✅ IMPORTANT (outside try)
            try:
                update = messagebox.askyesno('Update', "ARE YOU SURE UPDATE DATA")
            
                if update > 0:
                    conn = mysql.connector.connect(
                        host='localhost',
                        username='root',
                        password='123456',
                        database='management'
                    )  
                    my_cursor = conn.cursor()

                    my_cursor.execute(
                        'update criminal set case_no=%s,criminal_name=%s,nickname=%s,arrest_date=%s,crime_date=%s,address=%s,city=%s,age=%s,occupation=%s,birth_mark=%s,crime_type=%s,father_name=%s,gender=%s,most_wanted=%s where case_id=%s',
                        (
                            self.case_no.get(),
                            self.criminal_name.get(),
                            self.criminal_nickname.get(),
                            self.arrest_date.get(),
                            self.crime_date.get(),
                            self.address.get(),
                            self.city.get(),
                            self.age.get(),
                            self.occupation.get(),
                            self.birth_mark.get(),
                            self.crime_type.get(),
                            self.father_name.get(),
                            self.gender.get(),
                            self.var_radio.get(),
                            self.var_case_id.get()
                        )
                    )

                    conn.commit()
                    self.fetch_data()
                    self.clear_data()

                    messagebox.showinfo('Success','Criminal Record Updated Successfully')
                else:
                    return

            except Exception as es:
                messagebox.showerror('Error', f'Due To {str(es)}')

            finally:
                if conn is not None:
                    conn.close()   # ✅ safe close  
                    
                    
    #delete function
    def delete_data(self) :
        if self.var_case_id.get() == "":
            messagebox.showerror('Error','ALL FIELDS ARE REQUIRED', parent=self.root)
            
        else:
            try:
                
                delete = messagebox.askyesno('Delete', "ARE YOU SURE TO DELETE DATA")
                if delete>0:
                    
                    
                   conn=mysql.connector.connect(host='localhost',username='root',password='123456',database='management')  
                   my_cursor=conn.cursor() 
                   sql='delete from criminal where case_id=%s'
                   value=(self.var_case_id.get(),)
                   my_cursor.execute(sql,value)
                
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_data()
                self.clear_data()
                conn.close()
                
            except Exception as es:
                messagebox.showinfo('Success', 'CRIMINAL RECORD SUCCESFULLY DELETED')

            finally:
                if conn is not None:
                    conn.close()   # ✅ safe close    
                    
    #clear function
    def clear_data(self):
        self.var_case_id.set(""),
        self.case_no.set(""),
        self.criminal_name.set(""),
        self.criminal_nickname.set(""),
        self.arrest_date.set(""),
        self.crime_date.set(""),
        self.address.set(""),
        self.city.set(""),
        self.age.set(""),
        self.occupation.set(""),
        self.birth_mark.set(""),
        self.crime_type.set(""),
        self.father_name.set(""),
        self.gender.set(""),
        self.var_radio.set("")
                        
                        
    #search data
    def search_data(self):
        if self.var_com_search.get()=="":
            messagebox.showerror('Error','NOT FOUND')
        else:
            try:
                conn=mysql.connector.connect(host='localhost',username='root',password='123456',database='management')  
                my_cursor=conn.cursor() 
                my_cursor.execute('select * from criminal where ' +str(self.var_com_search.get())+" LIKE'%"+str(self.var_search.get()+"%'"))
                rows=my_cursor.fetchall()
                if len(rows)!=0:
                    self.criminal_table.delete(*self.criminal_table.get_children()) 
                    for i in rows:
                        self.criminal_table.insert("",END,values=i)
                    conn.commit()
                conn.close()  
            except Exception as es:
                messagebox.showinfo('Success', 'CRIMINAL RECORD SUCCESFULLY SEARCH')

            finally:
                if conn is not None:
                    conn.close()   # ✅ safe close              
                    
        
        
                            
                
                       
                 
                    
        
        
                        
                           
         
     
     
        
               
                  
        
        
        
        
        
        
        
        
        
        
        
        
        

        
        


if __name__ == "__main__":
    root = Tk()
    obj = criminal(root)
    root.mainloop()
    
    
    
    