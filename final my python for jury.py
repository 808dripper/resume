

import mysql.connector
mydb=mysql.connector.connect(host='localhost',user='root',password='1234',database='hms')
mycursor=mydb.cursor()

#main

def main():
    ch='y'
    while ch=='y':
        
        print('''Enter your choice:
        1 Admin
        2 Student
        0 Exit''')
        print()

        try:
            r = int(input('Enter your choice:'))
        except ValueError:
            print('Please enter a valid option number')
            continue
    
        if r==1:
            admin_login()
        elif r==2:
            stu_login()
        elif r==0:
            print()
            ch='n'
        else:
            print('Wrong input')
            

#functions
def admin_login():
    print()
    print('***WELCOME!! YOU ARE LOGGED IN AS AN ADMIN!***')
    print()
    ch='y'
    while ch=='y':
        print()
        print()
        print('LIST OF FUNCTIONS')
        print('''1 Student details
2 Wing Management
3 Floor Management
4 Room Management
5 Room Allocation
6 Staff Management
7 Complaint Management
8 Visitor Management
9 Hostel Management
0 Exit this mode
''')
        try:
            a = int(input('Enter the serial no of the function you want to perform:'))
        except ValueError:
            print('Please enter a number')
            continue

        if a==1:
            stu_func()
        elif a==2:
            wing_func()
        elif a==3:
            floor_func()
        elif a==4:
            room_func()
        elif a==5:
            room_allocation_func()
        elif a==6:
            staff_func()
        elif a==7:
            comp_func()
        elif a==8:
            visitor_func()
        elif a==9:
            hostel_func()
        elif a==0:
            ch='n'
        else:
            print()
            print('INVALID SERIAL NO CHOSEN!')
            print('TRY AGAIN!')
            




def stu_login():
    print()
    print('***WELCOME!! YOU ARE LOGGED IN AS A STUDENT***')
    print()
    ch='y'
    while ch=='y':
        print('LIST OF FUNCTIONS')
        print('''1 Complaints
2 Visitors
0 Exit
''')
        try:
            a=int(input('Enter the serial no of the function you want to perform:'))
        except ValueError:
            print('Please enter a number')
            continue
        if a==1:
            complaints()
        elif a==2:
            visitors()
        elif a==0:
            ch='n'
        else:
            print()
            print('INVALID SERIAL NO. CHOSEN!')
            print('TRY AGAIN!')
            








#COMPLAINTS
def complaints():
    opt='y'
    while opt=='y':
        print('1 File a complaint')
        print('2 View complaint status')
        print('0 Exit')

        try:
            choice = int(input('Enter the serial no of the function you want to perform:'))
        except ValueError:
            print('Please enter a number')
            continue
        
        if choice==1:
            complaint_file()
        elif choice==2:
            comp_status()
        elif choice==0:
            opt='n'
        else:
            print('Wrong input')
            
    
def complaint_file():
    try:
        stu_id=int(input('Enter your student id:'))
    except ValueError:
        print('Student id must be an integer')
        return
    cc=input('Enter the complaint category:')
    comp=input('Enter the complaint details:')
    query='insert into complaints(stu_id,comp_category,comp_details) values(%s,%s,%s)'
    s=(stu_id,cc,comp)
    mycursor.execute(query,s)
    mydb.commit()
    coid=mycursor.lastrowid
    print('Complaint successfully files')
    print('Your complaint ID is',coid)
    
    


def comp_status():
    try:
        cid=int(input('Enter the complaint id:'))
    except ValueError:
        print('Complaint id must be an integer')
        return
    q='select comp_status from complaints where comp_id=%s'
    mycursor.execute(q,(cid,))
    res=mycursor.fetchall()
    if res!=[]:
        for i in res:
            print(i[0])
    else:
        print('Complaint not found')
        


def comp_func():
    opt='y'
    while opt=='y':
        print('''Enter your choice:
        1 View complaints
        2 Update status
        0 Exit''')
        try:
            choice = int(input('Enter the serial no of the function you want to perform:'))
        except ValueError:
            print('Please enter a number')
            continue
        if choice==1:
            try:
                compid=int(input('Enter the complaint id to view:'))
            except ValueError:
                print('Complaint id should be a valid number')
                continue
            view_comp(compid)
        elif choice==2:
            try:
                compid=int(input('Enter the complaint id to update status:'))
            except ValueError:
                print('Complaint id should be a valid number')
                continue
            update_status(compid)
        elif choice==0:
            opt='n'
        else:
            print('Wrong input')    

def view_comp(cid):
    query='select * from complaints where comp_id=%s'
    val=(cid,)
    mycursor.execute(query,val)
    result=mycursor.fetchone()
    print(result)
    

def update_status(cid):
    query = '''
        update complaints 
        set comp_status = CASE WHEN comp_status = 'PENDING' THEN 'RESOLVED' ELSE 'PENDING' END 
        where comp_id = %s'''
    mycursor.execute(query, (cid,))
    mydb.commit()
    print(mycursor.rowcount, 'records updated')

    
#STUDENT
def stu_func():
    opt='y'
    while opt=='y':
        print()
        print('LIST OF FUNCTIONS')
        print('1 Enter new record')
        print('2 View all records ')
        print('3 View specific record')
        print('4 Update records')
        print('5 Delete a record')
        print('0 Exit')
        
        try:
            choice = int(input('Enter the serial no of the function you want to perform:'))
        except ValueError:
            print('Please enter a number')
            continue

        if choice==1:
            new_rec()
        elif choice==2:
            view_all()
        elif choice==3:
            try:
                a=int(input('Enter the student id to see record:'))
                view_rec(a)
            except ValueError:
                print('Student ID must be a number')
                continue
            
    
        elif choice==4:
            upd_rec()
        elif choice==5:
            try:
                a=int(input('Enter the student id to delete record:'))
                del_rec(a)
            except ValueError:
                print('Student ID must be a number')
                continue
                
        elif choice==0:
            opt='n'
        else:
            print('Wrong input')


    
def new_rec():
    while True:
        try:
            stu_id=int(input('Enter the student id:'))
            h_id=int(input('Enter the hostel id:'))
            break
        except ValueError:
            print("Student id and Hostel id must be valid numbers")
    f_name=input('Enter the first name of student:')
    l_name=input('Enter the last name of student:')
    sex=input('Enter the sex (m/f/o):')
    dob=input('Enter date of birth (yyyy-mm-dd):')
    con=input('Enter contact number:')
    em=input('Enter the email:')
    adh=input('Enter adhaar card number:')
    rno=input('Enter thr room number:')
    adm_d=input('Enter the admission date (yyyy-mm-dd):')
    course=input('Enter the course name:')
    bg=input('Enter the blood group:')
    med=input('Enter medical conditions, if any:')
    idm=input('Enter identification mark:')
    rel=input('Enter the religion:')
    st=input('Enter address (street):')
    city=input('Enter address (city):')
    sta=input('Enter address (state):')
    coun=input('Enter the country:')
    pc=input('Enter pin code:')
    mn=input("Enter mother's name :")
    mm=input("Enter mother's mail:")
    mc=input("Enter mother's contact :")
    mo=input("Enter mother's occupation:")
    fn=input("Enter father's name:")
    fm=input("Enter father's mail:")
    fc=input("Enter father's contact:")
    fo=input("Enter father's occupation:")
    lgn=input("Enter local guardian's name:")
    lgm=input("Enter local guardian's mail:")
    lgc=input("Enter local guardian's contact:")
    lgs=input("Enter local guardian's address (street):")
    lga=input("Enter local guardian's address (area):")
    lgp=input("Enter local guardian's pin code:")
    query='insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)'
    s=(stu_id,h_id,f_name,l_name,sex,dob,con,em,adh,rno,adm_d,course,bg,med,idm,rel,st,city,sta,coun,pc,mn,mm,mc,mo,fn,fm,fc,fo,lgn,lgm,lgc,lgs,lga,lgp)
    mycursor.execute(query,s)
    mydb.commit()
    print(mycursor.rowcount,'records inserted')
   


def view_rec(stu_id):
    query='select * from student where stu_id=%s'
    val=(stu_id,)
    mycursor.execute(query,val)
    result=mycursor.fetchall()
    if result!=[]:
        for x in result:
            print(x)
    else:
        print('No record found')
        
def view_all():
    mycursor.execute('select * from student;')
    myres=mycursor.fetchall()
    for x in myres:
        print(x)


def upd_rec():
    fields=['hostel_id','first_name','last_name','sex','dob','contact','email','adhaar_no','room_no','adm_date','course_name','blood_grp','medical_conditions','identification_mark','religion','street','city','state','country','pin_code','m_name','m_email','m_contact','m_occupation','f_name','f_email','f_contact','f_occupation','lg_name','lg_email','lg_contact','lg_street','lg_area','lg_pin_code']
    for i in range(len(fields)):
        print(i+1,fields[i])
    while True:
        try:
            opt=int(input("Enter the field number to update:"))
            if 1<=opt<= len(fields):
                f=fields[opt-1]
                break
            else:
                print('Enter a valid field number')
        except ValueError:
            print('Enter the correct field number')
        
            
    while True:
        try:
            sid=int(input('Enter the student_id to update:'))
            break
        except ValueError:
            print('Student id is a number')
            
    if f in ('hostel_id',):
        new=int(input('Enter the new value:'))
    else:
        new=input('Enter the new value')
    conf=input(f"Are you sure you want to update {f}of student id {sid} to {new}? (y/n)")
    if conf=='y':
        q=f"Update student set {f}=%s where stu_id=%s"
        val=(new,sid)
        mycursor.execute(q,val)
        mydb.commit()
        print(mycursor.rowcount,'records updated')
    else:
        print('No updation')

def del_rec(stu_id):
    query='delete from student where stu_id=%s'
    val=(stu_id,)

    mycursor.execute(query,val)
    mydb.commit()
    print(mycursor.rowcount,'records deleted')
    
    
# WING FUNCTIONS

def wing_func():
    opt='y'
    while opt=='y':
        print()
        print('''
        WING MANAGEMENT
        1 Add Wing
        2 Display Wing Details
        3 Update Wing Details
        4 Delete Wing
        0 Exit
        ''')
        try:
            choice = int(input('Enter the serial no of the function you want to perform:'))
        except ValueError:
            print('Please enter a number')
            continue

        if choice==1:
            add_wing()
        elif choice==2:
            display_wing()
        elif choice==3:
            update_wing()
        elif choice==4:
            delete_wing()
        elif choice==0:
            opt='n'
        else:
            print('Wrong input')


def add_wing():
    wid=input('Enter Wing ID:')
    try:
        nf=int(input('Enter number of floors:'))
    except ValueError:
        print('Enter a valid number')
        return

    q='insert into wings(wing_id,no_of_floors) values(%s,%s)'
    val=(wid,nf)

    mycursor.execute(q,val)
    mydb.commit()

    print(mycursor.rowcount,'records inserted')


def display_wing():
    mycursor.execute('select * from wings')
    res=mycursor.fetchall()

    for x in res:
        print(x)


def update_wing():
    wid=input('Enter Wing ID to update:')
    try:
        nf=int(input('Enter new number of floors:'))
    except ValueError:
        print('Enter a valid number')
        return

    q='update wings set no_of_floors=%s where wing_id=%s'
    val=(nf,wid)

    mycursor.execute(q,val)
    mydb.commit()

    print(mycursor.rowcount,'records updated')


def delete_wing():
    wid=input('Enter Wing ID to delete:')

    q='delete from wings where wing_id=%s'
    val=(wid,)

    mycursor.execute(q,val)
    mydb.commit()

    print(mycursor.rowcount,'records deleted')




# FLOOR FUNCTIONS

def floor_func():
    opt='y'
    while opt=='y':
        print()
        print('''
        FLOOR MANAGEMENT
        1 Add Floor
        2 Display Floor Details
        3 Update Floor Details
        4 Delete Floor
        0 Exit
        ''')
        try:
            choice = int(input('Enter the serial no of the function you want to perform:'))
        except ValueError:
            print('Please enter a number')
            continue

        if choice==1:
            add_floor()
        elif choice==2:
            display_floor()
        elif choice==3:
            update_floor()
        elif choice==4:
            delete_floor()
        elif choice==0:
            opt='n'
        else:
            print('Wrong input')


def add_floor():
    fid=input('Enter Floor ID:')
    try:
        nr=int(input('Enter number of rooms:'))
    except ValueError:
        print('Enter a valid number')
        return
    wid=input('Enter Wing ID:')

    q='insert into floors values(%s,%s,%s)'
    val=(fid,nr,wid)

    mycursor.execute(q,val)
    mydb.commit()

    print(mycursor.rowcount,'records inserted')


def display_floor():
    mycursor.execute('select * from floors')
    res=mycursor.fetchall()

    for x in res:
        print(x)


def update_floor():
    fid=input('Enter Floor ID to update:')
    try:
        nr=int(input('Enter new number of rooms:'))
    except ValueError:
        print('Enter a valid number')
        return

    q='update floors set no_of_rooms=%s where floor_id=%s'
    val=(nr,fid)

    mycursor.execute(q,val)
    mydb.commit()

    print(mycursor.rowcount,'records updated')


def delete_floor():
    fid=input('Enter Floor ID to delete:')

    q='delete from floors where floor_id=%s'
    val=(fid,)

    mycursor.execute(q,val)
    mydb.commit()

    print(mycursor.rowcount,'records deleted')



# ROOM FUNCTIONS

def room_func():
    opt='y'
    while opt=='y':
        print()
        print('''
        ROOM MANAGEMENT
        1 Add Room
        2 Display Room Details
        3 Update Room Details
        4 Delete Room
        0 Exit
        ''')

        try:
            choice = int(input('Enter the serial no of the function you want to perform:'))
        except ValueError:
            print('Please enter a number')
            continue

        if choice==1:
            add_room()
        elif choice==2:
            display_room()
        elif choice==3:
            update_room()
        elif choice==4:
            delete_room()
        elif choice==0:
            opt='n'
        else:
            print('Wrong input')


def add_room():
    rn=input('Enter Room Number:')
    rt=input('Enter Room Type:')
    fid=input('Enter Floor ID:')
    try:
        bq=int(input('Enter bed quantity:'))
    except ValueError:
        print('Bed quantity must be a number')
        return

    q='insert into rooms values(%s,%s,%s,%s)'
    val=(rn,rt,fid,bq)

    mycursor.execute(q,val)
    mydb.commit()

    print(mycursor.rowcount,'records inserted')


def display_room():
    mycursor.execute('select * from rooms')
    res=mycursor.fetchall()

    for x in res:
        print(x)


def update_room():
    rn=input('Enter Room Number to update:')
    rt=input('Enter new Room Type:')
    try:
        bq=int(input('Enter new bed quantity:'))
    except ValueError:
        print('Bed quantity must be a number')
        return

    q='update rooms set room_type=%s,bed_quantity=%s where room_no=%s'
    val=(rt,bq,rn)

    mycursor.execute(q,val)
    mydb.commit()

    print(mycursor.rowcount,'records updated')


def delete_room():
    rn=input('Enter Room Number to delete:')

    q='delete from rooms where room_no=%s'
    val=(rn,)

    mycursor.execute(q,val)
    mydb.commit()

    print(mycursor.rowcount,'records deleted')


# HOSTEL FUNCTIONS

def hostel_func():
    opt='y'
    while opt=='y':
        print()
        print('''
        HOSTEL MANAGEMENT
        1 Add Hostel
        2 Display Hostel Details
        3 Update Hostel Details
        4 Delete Hostel
        0 Exit
        ''')

        try:
            choice = int(input('Enter the serial no of the function you want to perform:'))
        except ValueError:
            print('Please enter a number')
            continue

        if choice==1:
            add_hostel()
        elif choice==2:
            display_hostel()
        elif choice==3:
            update_hostel()
        elif choice==4:
            delete_hostel()
        elif choice==0:
            opt='n'
        else:
            print('Wrong input')


def add_hostel():
    try:
        hid=int(input('Enter Hostel ID:'))
    except ValueError:
        print('Hostel ID must be a valid number')
        return
    name=input('Enter Hostel Name:')
    st=input('Enter street:')
    city=input('Enter city:')
    state=input('Enter state:')
    country=input('Enter country:')
    pin=input('Enter pin code:')
    try:
        max_c=int(input('Enter maximum capacity:'))
    except ValueError:
        print('Maximum capacity must be a valid number')
        return

    date=input('Enter date started (yyyy-mm-dd):')

    q='''insert into hostel
    (hostel_id,name,street,city,state,country,pin_code,max_capacity,date_started)
    values(%s,%s,%s,%s,%s,%s,%s,%s,%s)'''
    val=(hid,name,st,city,state,country,pin,max_c,date)

    try:
        mycursor.execute(q,val)
        mydb.commit()
        print(mycursor.rowcount,'records inserted')
    except:
        mydb.rollback()
        print('Could not add hostel')



def display_hostel():
    mycursor.execute('select * from hostel')
    res=mycursor.fetchall()

    for x in res:
        print(x)


def update_hostel():
    try:
        hid=int(input('Enter Hostel ID to update:'))
    except ValueError:
        print('Hostel ID must be a valid number')
        return
    name=input('Enter new Hostel Name:')
    try:
        capacity=int(input('Enter new maximum capacity:'))
    except ValueError:
        print('Maximum capacity must be a valid number')
        return

    q='update hostel set name=%s,max_capacity=%s where hostel_id=%s'
    val=(name,capacity,hid)

    mycursor.execute(q,val)
    mydb.commit()

    print(mycursor.rowcount,'records updated')


def delete_hostel():
    try:
        hid=int(input('Enter Hostel ID to delete:'))
    except ValueError:
        print('Hostel ID must be a valid number')
        return

    q='delete from hostel where hostel_id=%s'
    val=(hid,)

    mycursor.execute(q,val)
    mydb.commit()

    print(mycursor.rowcount,'records deleted')


# ROOM ALLOCATION FUNCTIONS

def room_allocation_func():
    opt='y'
    while opt=='y':
        print()
        print('''
        ROOM ALLOCATION MANAGEMENT
        1 Add Room Allocation
        2 Display Room Allocations
        3 Update Room Allocation
        4 Delete Room Allocation
        0 Exit
        ''')
        try:
            choice = int(input('Enter the serial no of the function you want to perform:'))
        except ValueError:
            print('Please enter a number')
            continue


        if choice==1:
            add_room_allocation()
        elif choice==2:
            display_room_allocation()
        elif choice==3:
            update_room_allocation()
        elif choice==4:
            delete_room_allocation()
        elif choice==0:
            opt='n'
        else:
            print('Wrong input')


def add_room_allocation():
    try:
        sid=int(input('Enter Student ID:'))
        bid=int(input('Enter Bed ID:'))
    except ValueError:
        print('Student ID and Bed ID must be valid numbers')
        return
    rn=input('Enter Room Number:')

    q='insert into room_allocation(stu_id,bed_id,room_no) values(%s,%s,%s)'
    val=(sid,bid,rn)

    mycursor.execute(q,val)
    mydb.commit()

    print(mycursor.rowcount,'records inserted')


def display_room_allocation():
    mycursor.execute('select * from room_allocation')
    res=mycursor.fetchall()

    for x in res:
        print(x)


def update_room_allocation():
    try:
        bid=int(input('Enter Bed ID to update:'))
        sid=int(input('Enter new Student ID:'))
    except ValueError:
        print('Bed ID and Student ID must be valid numbers')
        return
    rn=input('Enter new Room Number:')

    q='update room_allocation set stu_id=%s,room_no=%s where bed_id=%s'
    val=(sid,rn,bid)

    mycursor.execute(q,val)
    mydb.commit()

    print(mycursor.rowcount,'records updated')


def delete_room_allocation():
    try:
        bid=int(input('Enter Bed ID to delete:'))
    except ValueError:
        print('Bed ID must be a valid number')
        return

    q='delete from room_allocation where bed_id=%s'
    val=(bid,)

    mycursor.execute(q,val)
    mydb.commit()

    print(mycursor.rowcount,'records deleted')



#  VISITOR
def visitor_func():
    opt = 'y'
    while opt == 'y':
        print()
        print('LIST OF FUNCTIONS')
        print('1 Enter new visitor')
        print('2 View all visitors')
        print('3 View specific visitor')
        print('4 Update permission status')
        print('0 Exit')
        try:
            choice = int(input('Enter the serial no. of the function you want to perform:'))
        except ValueError:
            print('Please enter a number')
            continue

        if choice == 1:
            new_vis()
        elif choice == 2:
            view_all_vis()
        elif choice == 3:
            try:
                a = int(input('Enter the visitor id to see record:'))
            except ValueError:
                print('Please enter a number')
            else:
                view_vis(a)
        elif choice == 4:
            update_permission()
        elif choice == 0:
            opt = 'n'
        else:
            print('Wrong input')


def new_vis():
    try:
        vis_id = int(input('Enter the visitor id:'))
        stu_id = int(input('Enter the id of the student being visited:'))
    except ValueError:
        print('Visitor id and student id must be numbers')
        return
    name = input('Enter visitor name:')
    con = input('Enter contact number:')
    em = input('Enter email:')
    date = input('Enter date of visit (yyyy/mm/dd):')
    rel = input('Enter relation with student:')
    query = ('insert into visitors(vis_id,stu_id,name,contact,email,date,'
             'relation_with_stu,permission_status) values(%s,%s,%s,%s,%s,%s,%s,%s)')
    v = (vis_id, stu_id, name, con, em, date, rel, 'Pending')
    try:
        mycursor.execute(query, v)
        mydb.commit()
        print(mycursor.rowcount, 'record inserted. Permission status: Pending')
    except mysql.connector.Error as e:
        print('Could not save visitor:', e)


def view_vis(vis_id):
    try:
        mycursor.execute('select * from visitors where vis_id=%s', (vis_id,))
        rows = mycursor.fetchall()
        if not rows:
            print('No visitor found with that id')
        for x in rows:
            print(x)
    except mysql.connector.Error as e:
        print('Could not fetch visitor:', e)


def view_all_vis():
    try:
        mycursor.execute('select * from visitors')
        for x in mycursor.fetchall():
            print(x)
    except mysql.connector.Error as e:
        print('Could not fetch visitors:', e)


def update_permission():
    """Admin approves or rejects a visit request."""
    try:
        vis_id = int(input('Enter the visitor id:'))
    except ValueError:
        print('Please enter a number')
        return
    status = input('Enter permission status (Approved/Rejected):').strip().capitalize()
    if status not in ('Approved', 'Rejected'):
        print('Invalid status')
        return
    try:
        mycursor.execute('update visitors set permission_status=%s where vis_id=%s',
                         (status, vis_id))
        mydb.commit()
        print(mycursor.rowcount, 'record updated')
    except mysql.connector.Error as e:
        print('Could not update status:', e)



#STAFF
def staff_func():
    opt = 'y'
    while opt == 'y':
        print()
        print('LIST OF FUNCTIONS')
        print('1 Enter new staff record')
        print('2 View all staff')
        print('3 View specific staff member')
        print('0 Exit')
        try:
            choice = int(input('Enter the serial no of the function you want to perform:'))
        except ValueError:
            print('Please enter a number')
            continue

        if choice == 1:
            new_staff()
        elif choice == 2:
            view_all_staff()
        elif choice == 3:
            try:
                a = int(input('Enter the staff id to see record:'))
            except ValueError:
                print('Please enter a number')
            else:
                view_staff(a)
        elif choice == 0:
            opt = 'n'
        else:
            print('Wrong input')


def new_staff():
    try:
        sid = int(input('Enter the staff id:'))
    except ValueError:
        print('Staff id must be a number')
        return
    f_name = input('Enter first name:')
    l_name = input('Enter last name:')
    dob = input('Enter date of birth (yyyy/mm/dd):')
    sex = input('Enter the sex (m/f/o):')
    con = input('Enter contact number:')
    em = input('Enter email:')
    adh = input('Enter aadhaar number:')
    desig = input('Enter designation:')
    idm = input('Enter identification mark:')
    bg = input('Enter blood group:')
    med = input('Enter medical conditions, if any:')
    try:
        sal = float(input('Enter salary:'))
    except ValueError:
        print('Salary must be a number')
        return
    wh = input('Enter working hours:')
    wd = input('Enter working days:')
    jd = input('Enter joining date (yyyy/mm/dd):')
    st = input('Enter address (street):')
    area = input('Enter address (area):')
    pc = input('Enter pin code:')
    query = 'insert into staff values(' + ','.join(['%s'] * 19) + ')'
    s = (sid, f_name, l_name, dob, sex, con, em, adh, desig, idm, bg, med,
         sal, wh, wd, jd, st, area, pc)
    try:
        mycursor.execute(query, s)
        mydb.commit()
        print(mycursor.rowcount, 'record inserted')
    except mysql.connector.Error as e:
        print('Could not save staff record:', e)


def view_staff(sid):
    try:
        mycursor.execute('select * from staff where staff_id=%s', (sid,))
        rows = mycursor.fetchall()
        if not rows:
            print('No staff member found with that id')
        for x in rows:
            print(x)
    except mysql.connector.Error as e:
        print('Could not fetch staff member:', e)


def view_all_staff():
    try:
        mycursor.execute('select * from staff')
        for x in mycursor.fetchall():
            print(x)
    except mysql.connector.Error as e:
        print('Could not fetch staff:', e)

  

main()
mycursor.close()
mydb.close()
