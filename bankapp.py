from config.def_bank import DefBank

class BankApp(DefBank):

    def __init__(self, name, db_name, db_pass):
        super().__init__(name, db_name, db_pass)

    def home(self):
        print(f'''
              \nHOME
              You are welcome to {self.BankName()}
              1. Create account
              2. Log in
              3. Forgot Password
              4. About the Bank
              5. Contact/ Customer Support
              6. Terms & Conditions
              #  Exit
              ''')
        
        choice = input('Choice: ')
        if choice == '1':
            self.register()
        elif choice == '2':
            self.signin()
        elif choice == '3':
            self.forgot_pass()
        elif choice == '4':
            self.about_bank()
        elif choice == '5':
            self.contact_support()
        elif choice == '6':
            self.terms_conditions()
        elif choice == '#':
            exit
        else:
            print('Are you sure you put in a valid number from the options?')
            self.home()


    def register(self):
        fullname = input('Fullname: ')
        email = input('Email: ')
        password1 = input('Password: ')
        password2 = input('Confirm Password: ')
        question = "What is your mother's first name?"
        Ans = input(question + " ")

        result = self.CreateAccount(fullname, email, password1, password2, Ans)
        
        message = result['message']
        print(message)

        if result['status']:   
            self.signin()
        else:
            self.home()



    def signin(self):
        print('\nSign in')
        email = input('Email: ')
        password = input('Password: ')

        result = self.Login(email, password)
        message = result['message']
        if result['status']:
            print(message)
            print(result['data'])
            user = result['data']
            self.dashboard(user)


        else:
            print(message)
            self.signin()


    def forgot_pass(self):
        print('\nFORGOT PASSWORD')
        email = input('Enter your email: ')
        question = "What is your mother's first name?"
        Ans = input(question + " ")

        result = self.FP(Ans, email)
        print(result['message'])  

        self.home()

    def about_bank(self):
        print('''
        ABOUT PUB BANK
        -------------------------------------
        PUB Bank is a leading financial institution committed to providing secure,
        innovative, and customer-centered banking solutions.

        Established in 2005, PUB Bank has grown to serve millions of customers
        across Nigeria and beyond, offering a wide range of services including
        savings, current accounts, loans, and digital banking.

        OUR MISSION:
        To empower individuals and businesses through accessible and reliable
        financial services.

        OUR VISION:
        To be the most trusted and innovative bank in Africa.

        OUR VALUES:
        - Integrity
        - Innovation
        - Customer satisfaction
        - Accountability
        - Excellence

        PUB Bank is licensed and regulated by the Central Bank of Nigeria (CBN).
        -------------------------------------
        ''')
        self.home()


    def contact_support(self):
        print('''
        CONTACT / CUSTOMER SUPPORT
        ----------------------------------------
        We're always here to help you.

         CUSTOMER CARE:
        Call us: 0700-PUB-BANK (0000-000-0000)
        WhatsApp: +234 000 000 0000

         EMAIL SUPPORT:
        support@pubbank.com
        complaints@pubbank.com

         SOCIAL MEDIA:
        Twitter: @pubbank_ng
        Facebook: facebook.com/pubbank
        Instagram: @pubbank_official

         HEAD OFFICE:
        12 Marina Street, Lagos Island, Nigeria

         WORKING HOURS:
        Monday - Friday: 8:00 AM - 5:00 PM
        Saturday: 9:00 AM - 2:00 PM

         EMERGENCY:
        Report lost or stolen card immediately:
        +234 000 000 0000

        ----------------------------------------
        Thank you for banking with PUB.
        ''')
        self.home()


    def terms_conditions(self):
        print('''
        TERMS AND CONDITIONS
        ----------------------------------------
        Welcome to PUB Bank. By using our mobile banking services,
        you agree to the following terms and conditions:

        1. ACCEPTANCE OF TERMS:
        By creating an account or using this app, you agree to abide
        by all terms stated here.

        2. ACCOUNT OWNERSHIP:
        Each account is personal and non-transferable. PUB Bank may
        suspend or close any account used for fraudulent activity.

        3. USER RESPONSIBILITY:
        You are responsible for keeping your password and security
        details confidential. The bank will not be liable for losses
        arising from your negligence.

        4. PRIVACY AND DATA PROTECTION:
        PUB Bank is committed to protecting your personal information
        and will not disclose your data to third parties without consent,
        except as required by law.

        5. TRANSACTIONS:
        All transactions are processed in real-time, subject to network
        availability. The bank reserves the right to verify any transaction.

        6. SERVICE AVAILABILITY:
        Services may be temporarily unavailable due to maintenance
        or system upgrades.

        7. CHARGES AND FEES:
        Standard transaction and maintenance fees may apply.

        8. LIABILITY:
        PUB Bank shall not be responsible for unauthorized transactions
        resulting from user negligence.

        9. TERMINATION:
        PUB Bank may suspend or terminate any account that violates
        these terms.

        10. GOVERNING LAW:
            These terms are governed by the laws of the Federal Republic
            of Nigeria.

        Thank you for choosing PUB Bank.
        ----------------------------------------
        ''')
        self.home()




    def dashboard(self, user):
        print(f'''
              \nDASHBOARD
              Welcome back {user[1]}, what activity do you want to proceed with?
              1. Check account balance
              2. Check my transaction history
              3. Withdraw
              4. Transfer
              5. Deposit
              6. Change my password
              7. Show my account number
              #. Go back home

        ''')
        choice = input('Choice: ')
        if choice == '1':
            self.account_bal(user)
        elif choice == '2':
            self.trans_hist(user)
        elif choice == '3':
            self.withdraw(user[2])
        elif choice == '4':
            self.transfer(user)
        elif choice == '5':
            self.__deposit(user[2])
        elif choice == '6':
            self.change_pass(user)
        elif choice == '7':
            self.acc_no(user)
        elif choice == '#':
            self.home()
        else:
            print('Are you sure you put in a valid number from the options?')
            self.dashboard(user)


    def account_bal(self, user):
        print(f"Your account balance is {user[5]}")
        self.dashboard(user)

    def trans_hist(self, user):
        print('\nTRANSACTION HISTORY')
        email = user[2]
        transactions = self.getTransactions(email)

        if not transactions:
            print("No transactions found.")
        else:
            for trans in transactions:
                print(f"{trans[0]} - ₦{trans[1]} on {trans[2].strftime('%Y-%m-%d %H:%M:%S')}")

        self.dashboard(user)


    def withdraw(self, email):
        print('\nWithdraw')
        amount = float(input('Amount: '))
        result = self.performWithdraw(email, amount)
        message = result['message']
        print(message)

        if result['status']:
            user = result['data']
            
        else:
            user = self.fetchUser(email)
           
        self.dashboard(user)


    def transfer(self, user):
        print('\nTRANSFER')
        email = user[2]
        receiver_account = input('Enter receiver account number: ')
        amount = float(input('Enter amount: '))

        result = self.TransferMoney(email, receiver_account, amount)
        print(result['message'])

        if result['status']:
            user = result['data']
        else:
            user = self.fetchUser(email)

        self.dashboard(user)

    def __deposit(self, email):
        print('\nDEPOSIT')
        amount = float(input('Amount: '))
        result = self.DepositMoney(email, amount)
        message = result['message']
        print(message)

        if result['status']:
            user = result['data']
            
        else:
            user = self.fetchUser(email)
            
        self.dashboard(user)


    def change_pass(self, user):
        print('\nCHANGE PASSWORD')
        email = user[2]  
        old_pass = input('Enter your old password: ')
        new_pass1 = input('Enter new password: ')
        new_pass2 = input('Confirm new password: ')

        result = self.ChangePass(email, old_pass, new_pass1, new_pass2)
        print(result['message'])

        self.dashboard(user)


    def acc_no(self, user):
        print(f"""It seems you've forgotten your account number, but don't worry, we've got you.
              Here is your account number, {user['account_no']}
              """)




bank = BankApp('PUB', 'august_db', '')
bank.home()