from random import randint
import mysql.connector as sql


class DefBank:
    __bank_name = None
    __host= '127.0.0.1'
    __port= '3306'
    __user= 'root'
    __password= ''
    __database= None
    __conn=None
    __cursor=None


    def __init__(self, name, db_name, db_pass):
        self.__bank_name = name
        self.__database = db_name
        self.__password = db_pass

        self.__conn = sql.connect(
            host= self.__host,
            port= self.__port,
            user= self.__user,
            password= self.__password,
            database= self.__database
        )
        self.__conn.autocommit = True
        self.__cursor = self.__conn.cursor()

    def CreateAccount(self, fullname, email, pass1, pass2, Ans):
        if '@' not in email or '.' not in email:
            return{
                'status': False,
                'message': 'Invalid email format.'
            }
        if pass1 != pass2:
            return{
            'status': False,
            'message': 'Passwords do not match'
        }
        else:

            account_no = randint(1000000000, 1099999999)
        
            
            query = 'INSERT INTO customer_table(fullname, email, password, account_no, security_answer) VALUES(%s, %s, %s, %s, %s)'
            values = (fullname, email, pass1, account_no, Ans)
            self.__cursor.execute(query, values)

            return{
                'status': True,
                'message': 'Account created successfully',
            }
    

    def Login(self, email, password):
        if '@' not in email or '.' not in email:
            return{
                'status': False,
                'message': 'Invalid email format.'
            }
        
        query = "SELECT * FROM customer_table WHERE email = %s AND password=%s"
        values= (email, password)
        self.__cursor.execute(query, values)
        user = self.__cursor.fetchone()
        if user:
                return{
                    'status': True,
                    'message': 'Login successfull',
                    'data': user
                }
        else:
            return{
                'status': False,
                'message': 'Invalid Email or Password'
            }


    def FP(self, Ans, email):
        query = "SELECT password, security_answer FROM customer_table WHERE email = %s"
        value = (email,)
        self.__cursor.execute(query, value)
        result = self.__cursor.fetchone()

        if result:
            stored_password, stored_answer = result
            if stored_answer.lower().strip() == Ans.lower().strip():
                return {
                    'status': True,
                    'message': f"Your password is: {stored_password}"
                }
            else:
                return {
                    'status': False,
                    'message': 'Incorrect security answer'
                }
        else:
            return {
                'status': False,
                'message': 'Email not found'
            }


    


    def fetchUser(self, email):
        query = "SELECT * FROM customer_table WHERE email=%s"
        value = (email,)
        self.__cursor.execute(query, value)
        user = self.__cursor.fetchone()
        return user
    
    def updateBalance(self, email, balance):
        query = "UPDATE customer_table SET account_balance=%s WHERE email=%s"
        values= (balance, email)
        self.__cursor.execute(query, values)
        return True
    
    def recordTransaction(self, email, trans_type, amount):
        query = "INSERT INTO transactions (email, trans_type, amount) VALUES (%s, %s, %s)"
        values = (email, trans_type, amount)
        self.__cursor.execute(query, values)
        return True


    def DepositMoney(self, email, amount:float):
        if amount <= 0:
             return{
                  'status': False,
                  'message': "Invalid amount"
             }
        
        user = self.fetchUser(email)
        
        if user:
                balance = user[5]
                new_balance = float(balance) + amount
                self.updateBalance(email, new_balance)
                self.recordTransaction(email, 'Deposit', amount)


                user = self.fetchUser(email)

                return{
                    'status': True,
                    'message': f'{amount} deposited successfully',
                    'data': user
                }
            
        return{
                    'status': False,
                    'message': 'User not found'
                }


    def performWithdraw(self, email, amount:float):
        if amount <= 0:
          return{
                  'status': False,
                  'message': "Invalid amount"
             }
        user = self.fetchUser(email)
    
        if user:
                balance = user[5]
                if balance < amount:
                    return{
                        'status': False,
                        'message': "Insufficient fund"
                    }


                new_balance = float(balance) - amount
                self.updateBalance(email, new_balance)
                self.recordTransaction(email, 'Withdraw', amount)


                user = self.fetchUser(email)

                return{
                    'status': True,
                    'message': f'{amount} withdrawn successfully',
                    'data': user
                }
        
        return{
            'status': False,
            'message': 'User not found'
        }
    

    def TransferMoney(self, sender_email, receiver_account_no, amount):
        if amount <= 0:
            return {
                'status': False,
                'message': "Invalid amount"
            }

        sender = self.fetchUser(sender_email)
        if not sender:
            return {
                'status': False,
                'message': "Sender not found"
            }

        sender_balance = float(sender[5])
        if sender_balance < amount:
            return {
                'status': False,
                'message': "Insufficient funds"
            }

        query = "SELECT * FROM customer_table WHERE account_no = %s"
        value = (receiver_account_no,)
        self.__cursor.execute(query, value)
        receiver = self.__cursor.fetchone()

        if not receiver:
            return {
                'status': False,
                'message': "Receiver account not found"
            }


        new_sender_balance = sender_balance - amount
        receiver_balance = float(receiver[5]) + amount

        self.updateBalance(sender_email, new_sender_balance)
        self.updateBalance(receiver[2], receiver_balance)

        self.recordTransaction(sender_email, 'Transfer (Sent)', -amount)
        self.recordTransaction(receiver[2], 'Transfer (Received)', amount)

        sender = self.fetchUser(sender_email)

        return {
            'status': True,
            'message': f'Transfer of ₦{amount} to {receiver[1]} successful',
            'data': sender
        }

    def ChangePass(self, email, old_pass, new_pass1, new_pass2):
        
        if new_pass1 != new_pass2:
            return {
                'status': False,
                'message': 'New passwords do not match'
            }

        
        query = "SELECT * FROM customer_table WHERE email = %s AND password = %s"
        values = (email, old_pass)
        self.__cursor.execute(query, values)
        user = self.__cursor.fetchone()

        if not user:
            return {
                'status': False,
                'message': 'Invalid email or old password'
            }

        
        update_query = "UPDATE customer_table SET password = %s WHERE email = %s"
        update_values = (new_pass1, email)
        self.__cursor.execute(update_query, update_values)

        return {
            'status': True,
            'message': 'Password changed successfully'
        }
    

    def recordTransaction(self, email, trans_type, amount):
        query = "INSERT INTO transactions (email, trans_type, amount) VALUES (%s, %s, %s)"
        values = (email, trans_type, amount)
        self.__cursor.execute(query, values)
        return True
    
    def getTransactions(self, email):
        query = "SELECT trans_type, amount, trans_date FROM transactions WHERE email = %s ORDER BY trans_date DESC"
        value = (email,)
        self.__cursor.execute(query, value)
        transactions = self.__cursor.fetchall()
        return transactions
            





    def BankName(self):
        return self.__bank_name