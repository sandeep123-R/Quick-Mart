# import mysql.connector

# from flask import *
# app=Flask(__name__)
# mydb = mysql.connector.connect(  
#     host="localhost",  
#     user="root",  
#     password="sandeep123", 
#     database="project"
 
   
# ) 

# @app.route('/is', methods=['GET', 'POST'])
# def login():
#    if request.method == 'POST':
        
#         full_name = request.form.get('full_name', None)
#         email = request.form['email']
#         phone_number = request.form.get('phone_number', None)
#         date = request.form.get('date', None)
#         additional_notes = request.form.get('additional_notes', None)

#         mycursor = mydb.cursor() 

#         insert_query = """
#             INSERT INTO login_form(full_name, email, phone_number, date, additional_notes)
#             VALUES (%s, %s, %s, %s, %s)
#         """

#         mycursor.execute(insert_query, (full_name, email, phone_number, date, additional_notes))
#         mydb.commit()
#         mycursor.close()

#         return redirect('/sus')
#    return render_template('login.html')


# @app.route('/sus')
# def suc():
#     return "Login succesfully"






# if __name__=='__main__':
#     app.run(host='0.0.0.0', port=5000,debug=True)