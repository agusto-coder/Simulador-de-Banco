class User:
    def __init__(self):
        self.records = dict()
        self.can_access = False

    def verify_access(self):
        return self.can_access

    def register(self, user, password):
        if user not in self.records:
            self.records.update({user: password})
            return True
        return False

    def log_in(self, user_name, password):
        if user_name in self.records and password == self.records.get(user_name):
            self.can_access = True
            return True
        return False


class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    @property
    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount < 1:
            return False
        self.__balance += amount
        return True

    def withdraw(self, amount):
        if self.__balance == 0:
            return None
        if amount < 1 or amount > self.__balance:
            return False
        self.__balance -= amount
        return True


class UserMenu:
    def register_menu(self, user_object):
        while True:
            print("--USER REGISTRATION--")
            print('Type "exit" to leave the records program.')

            user_name = input("User name: ").strip()

            if user_name.lower() == "exit":
                return

            password = input("Password: ").strip()

            if password.lower() == "exit":
                return

            verification = input(
                f"Are you sure you want to set the user name to {user_name} and the password you entered? "
            ).strip()

            if verification.lower() in ["yes", "y"]:

                result = user_object.register(user_name, password)

                if result:
                    print("Registration successful.")
                    return True
                else:
                    print("Registration failed. User already registered.")

            elif verification.lower() == "no":
                continue
            else:
                print("I didn't understand the instruction.")

    def log_in_menu(self, user_object):
        attempts = 0

        while True:

            if attempts == 3:
                print("You have reached the maximum of 3 attempts.")
                return False

            print("--LOG IN--")
            print('Type "exit" to leave the program.')

            user_name = input("User name: ").strip()

            if user_name.lower() == "exit":
                return False

            password = input("Password: ").strip()

            if password.lower() == "exit":
                return False

            result = user_object.log_in(user_name, password)

            if result:
                print("Login successful.")
                return True
            else:
                print("Incorrect username and/or password.")
                attempts += 1


class BankAccountMenu:
    def deposit_menu(self, bank_account_object, user_object):
        access_result = user_object.verify_access()

        if not access_result:
            print("Unable to perform this action. You are not logged in.")
            return False

        while True:
            print("--DEPOSIT MONEY--")

            try:
                deposit_amount = int(input("Enter the amount to deposit: "))
            except ValueError:
                print("You must enter an integer.")
                continue

            result = bank_account_object.deposit(deposit_amount)

            if result:
                print(f"${deposit_amount} deposited successfully.")
                return True
            else:
                print("You cannot deposit less than $1.")

    def withdraw_menu(self, bank_account_object, user_object):
        access_result = user_object.verify_access()

        if not access_result:
            print("Unable to perform this action. You are not logged in.")
            return False

        while True:
            print("--WITHDRAW MONEY--")

            try:
                withdrawal_amount = int(input("Enter the amount to withdraw: "))
            except ValueError:
                print("You must enter an integer.")
                continue

            result = bank_account_object.withdraw(withdrawal_amount)

            if result is None:
                print("Your balance is $0. You cannot withdraw any money.")
            elif result:
                print("Withdrawal successful.")
                return True
            else:
                print(
                    "Invalid withdrawal. You cannot withdraw less than $1 "
                    "or more than your available balance."
                )

    def show_balance_menu(self, bank_account_object, user_object):
        access_result = user_object.verify_access()

        if not access_result:
            print("Unable to perform this action. You are not logged in.")
            return False

        result = bank_account_object.get_balance
        print(result)


class MainMenu(UserMenu, BankAccountMenu):
    def main_menu(self):

        OPTIONS = {
            1: lambda: self.register_menu(user),
            2: lambda: self.log_in_menu(user),
            3: lambda: self.deposit_menu(bank_account_user, user),
            4: lambda: self.withdraw_menu(bank_account_user, user),
            5: lambda: self.show_balance_menu(bank_account_user, user),
        }

        while True:

            print("""
    1. Register.
    2. Log in.
    3. Deposit money.
    4. Withdraw money.
    5. Show available balance.
    """)

            try:
                user_option = int(input("Choose an option: "))
            except ValueError:
                print("You must enter an integer.")
                continue

            if user_option in OPTIONS:
                OPTIONS[user_option]()
            else:
                print("That option does not exist.")


if __name__ == "__main__":
    user = User()
    bank_account_user = BankAccount(10000)
    menu = MainMenu()

    menu.main_menu()
