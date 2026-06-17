import mysql.connector

conn = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    password = '1234',
    database = 'vanshika'
    )

cursor = conn.cursor()


while True:
    print('========Student management system=========')
    print('Press 1 , Add student')
    print('Press 2 , Delete student')
    print('Press 3 , Update student')
    print('Press 4 , Search student')
    print('Press 5 , Show student')
    print('Press 6 , exit')

    choice = int(input('Enter your choice: '))

    if choice == 1:
        name = input('Enter your name: ')
        age = int(input('enter your age: '))

        query = f"insert into chiku(name,age)values('{name}',{age})"

        cursor.execute(query)
        conn.commit()
        print('Added data succesfuly')

    elif choice == 2:

        print('Aap kaise delete karna chahte hai')
        op = int(input('1.id 2.name 3.null 0. i dont wanna delete '))
        if op==1:
            id = input('enter student id to delete: ')
            query = f"delete from chiku where id = '{id}'"
        elif op==2:
            name = input('enter student name to delete: ')
            query = f"delete from chiku where name = '{name}'"
        elif op==3:
            query = f"delete from chiku where id is null"
        else:
            print('Ok aap delete nhi karna chahte hai....r')
            
        

       
        cursor.execute(query)
        conn.commit()
        print('data delete succesfuly')

    elif choice == 3:
        old_name = input('enter old name: ')
        new_name = input('enter new name: ')
        query = f"update chiku set name = '{new_name}' where name = '{old_name}'"

        cursor.execute(query)
        conn.commit()
        print('Data updated succesfuly')

    elif choice == 4:
        name = input('enter student name: ')
        query = f" select*from chiku where name = '{name}'"

        cursor.execute(query)
        result = cursor.fetchall()
        for row in result:
            print(row)
        print('Data update succesfuly')

    elif choice == 5:
        query = f" select * from chiku"
        cursor.execute(query)
        result = cursor.fetchall()
        for row in result:
            print(row)

    elif choice == 6:
        print('Exit Program, Thankyou')
        break

    else:
        print('invalid choice')
        
        


    
    
        
        
        

    
        
        
