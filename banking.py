import oracledb
import csv
import json
from datetime import datetime


# ---------------- DATABASE CONNECTION ----------------
class DBConnection:
    def __init__(self):
        try:
            self.conn = oracledb.connect(
                user="team38_sabitha",
                password="team38_sabitha",
                dsn="ec2-3-111-0-185.ap-south-1.compute.amazonaws.com:1521/orcl"
            )
            self.cursor = self.conn.cursor()
            print("DB Connected Successfully ✅")

        except Exception as e:
            print("DB Connection Error:", e)
            self.conn = None
            self.cursor = None


# ---------------- CUSTOMER OPERATIONS ----------------
class Customer(DBConnection):

    def __init__(self):
        super().__init__()

    def generate_password(self, mobile, email):
        mobile = mobile.strip()
        email = email.strip()
        pos = email.find('@')
        return mobile[:4] + email[pos-4:pos]

    def login(self, mobile, pwd):
        if not self.cursor:
            print("Database not connected ❌")
            return None

        query = """
        SELECT cust_id, cust_name, pwd
        FROM CUST_REGISTER
        WHERE mobile=:1
        """

        self.cursor.execute(query, [mobile.strip()])
        result = self.cursor.fetchone()

        if result:
            db_pwd = result[2]

            # Debug print (remove later if not needed)
            print("DEBUG → DB Password:", db_pwd)

            if db_pwd and db_pwd.strip() == pwd.strip():
                return result[0], result[1]

        return None

    def view_profile(self, cust_id):
        if not self.cursor:
            print("Database not connected ❌")
            return None

        query = """
        SELECT cust_name, mobile, email
        FROM CUST_REGISTER
        WHERE cust_id=:1
        """
        self.cursor.execute(query, [cust_id])
        return self.cursor.fetchone()

    def update_mobile(self, cust_id, new_mobile):
        if not self.cursor:
            print("Database not connected ❌")
            return

        self.cursor.execute(
            "SELECT email FROM CUST_REGISTER WHERE cust_id=:1",
            [cust_id]
        )
        result = self.cursor.fetchone()

        if result:
            email = result[0]
            new_pwd = self.generate_password(new_mobile, email)

            self.cursor.execute("""
            UPDATE CUST_REGISTER
            SET mobile=:1, pwd=:2
            WHERE cust_id=:3
            """, [new_mobile, new_pwd, cust_id])

            self.conn.commit()
            print("Mobile updated successfully")
            print("New Password:", new_pwd)
        else:
            print("Customer not found")

    def update_email(self, cust_id, new_email):
        if not self.cursor:
            print("Database not connected ❌")
            return

        self.cursor.execute(
            "SELECT mobile FROM CUST_REGISTER WHERE cust_id=:1",
            [cust_id]
        )
        result = self.cursor.fetchone()

        if result:
            mobile = result[0]
            new_pwd = self.generate_password(mobile, new_email)

            self.cursor.execute("""
            UPDATE CUST_REGISTER
            SET email=:1, pwd=:2
            WHERE cust_id=:3
            """, [new_email, new_pwd, cust_id])

            self.conn.commit()
            print("Email updated successfully")
            print("New Password:", new_pwd)
        else:
            print("Customer not found")


# ---------------- BALANCE FROM CSV ----------------
class Balance:
    def check_balance(self, cust_id):
        try:
            with open("balance.csv", "r") as file:
                reader = csv.reader(file)
                next(reader)

                for row in reader:
                    if int(row[0]) == cust_id:
                        print(f"Balance: Rs {row[1]}")
                        return

            print("Balance record not found")

        except FileNotFoundError:
            print("balance.csv file not found")


# ---------------- TRANSACTIONS FROM JSON ----------------
class Transactions:
    def last_five(self, cust_id):
        try:
            with open("transactions.json", "r") as file:
                data = json.load(file)

            cust_trans = [t for t in data if t["cust_ID"] == cust_id]

            cust_trans.sort(
                key=lambda x: datetime.strptime(x["dot"], "%d-%b-%Y"),
                reverse=True
            )

            print("\nTYPE   DATE          AMOUNT")
            print("-" * 35)

            for tran in cust_trans[:5]:
                print(f'{tran["tran_type"]}     {tran["dot"]}     {tran["amt"]}')

        except FileNotFoundError:
            print("transactions.json file not found")


# ---------------- MAIN BANKING SYSTEM ----------------
class BankingSystem:
    def __init__(self):
        self.customer = Customer()
        self.balance = Balance()
        self.transactions = Transactions()

    def menu(self, cust_id, cust_name):
        while True:
            print(f"\nWelcome {cust_name}")
            print("------ M E N U ------")
            print("1. View Profile")
            print("2. Edit Mobile Number")
            print("3. Edit Email ID")
            print("4. Check Balance")
            print("5. Check Last Five Transactions")
            print("6. EXIT")

            choice = input("Enter your choice: ")

            if choice == "1":
                profile = self.customer.view_profile(cust_id)
                if profile:
                    print("\nName:", profile[0])
                    print("Mobile:", profile[1])
                    print("Email:", profile[2])
                else:
                    print("Profile not found")

            elif choice == "2":
                new_mobile = input("Enter new mobile: ")
                self.customer.update_mobile(cust_id, new_mobile)

            elif choice == "3":
                new_email = input("Enter new email: ")
                self.customer.update_email(cust_id, new_email)

            elif choice == "4":
                self.balance.check_balance(cust_id)

            elif choice == "5":
                self.transactions.last_five(cust_id)

            elif choice == "6":
                print("Thank you!")
                break

            else:
                print("Invalid choice")

    def start(self):
        print("LOGIN")
        mobile = input("User ID: ").strip()
        pwd = input("Password: ").strip()

        result = self.customer.login(mobile, pwd)

        if result:
            cust_id, cust_name = result
            print("Login Successful ✅")
            self.menu(cust_id, cust_name)
        else:
            print("Invalid Credentials ❌")


# ---------------- ENTRY POINT ----------------
if __name__ == "__main__":
    app = BankingSystem()
    app.start()
