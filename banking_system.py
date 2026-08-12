import random


class Account:
    def __init__(self, owner_name, starting_balance=0):
        self.owner = owner_name
        self.balance = starting_balance
        self.account_number = random.randint(10000000, 99999999)
        self.transactions_history = []

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        self.transactions_history.append(("deposit", amount))
        print(f"Deposited ${amount}. New balance: ${self.balance}.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return
        if amount > self.balance:
            print("Insufficient funds for this withdrawal.")
            return
        self.balance -= amount
        self.transactions_history.append(("withdraw", amount))
        print(f"Withdrew ${amount}. New balance: ${self.balance}.")

    def check_balance(self):
        print(f"Account #{self.account_number} ({self.owner}) balance: {self.balance}")

    def print_history(self):
        print(f"--- Transaction history for {self.owner} ---")
        if not self.transactions_history:
            print("No transactions yet.")
        for entry in self.transactions_history:
            print(entry)


class BankSystem:
    def __init__(self):
        self.accounts = {}

    def create_account(self, owner_name, starting_balance=0):
        new_account = Account(owner_name, starting_balance)
        self.accounts[new_account.account_number] = new_account
        print(f"Account created! Number: {new_account.account_number}, Owner: {owner_name}")
        return new_account

    def find_account(self, account_number):
        account = self.accounts.get(account_number)
        if account is None:
            print(f"No account found with number: {account_number}")
        return account

    def list_accounts(self):
        if not self.accounts:
            print("No accounts yet.")
            return
        print("--- All Accounts ---")
        for acc in self.accounts.values():
            print(f"#{acc.account_number} - {acc.owner} - Balance: {acc.balance}")

    def update_owner_name(self, account_number, new_name):
        account = self.find_account(account_number)
        if account:
            account.owner = new_name
            print(f"Account #{account_number} owner updated to {new_name}")

    def delete_account(self, account_number):
        if account_number in self.accounts:
            del self.accounts[account_number]
            print(f"Account #{account_number} deleted.")
        else:
            print(f"No account found with number: {account_number}")

    def transfer(self, from_number, to_number, amount):
        from_account = self.find_account(from_number)
        to_account = self.find_account(to_number)

        if from_account is None or to_account is None:
            return

        if amount > from_account.balance:
            print("Insufficient funds for transfer.")
            return

        from_account.withdraw(amount)
        to_account.deposit(amount)
        print(f"Transferred ${amount} from Account #{from_number} to Account #{to_number}.")


def main():
    bank = BankSystem()

    while True:
        print("\n===== BANKING SYSTEM MENU =====")
        print("1. Create account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check balance")
        print("5. Transfer")
        print("6. View transaction history")
        print("7. List all accounts")
        print("8. Update account owner name")
        print("9. Delete account")
        print("0. Quit")

        choice = input("Choose an option: ")

        if choice == '1':
            name = input("Enter account owner's name: ")
            starting_balance = float(input("Enter starting balance: "))
            bank.create_account(name, starting_balance)

        elif choice == '2':
            num = int(input("Enter account number: "))
            account = bank.find_account(num)
            if account:
                amount = float(input("Enter deposit amount: "))
                account.deposit(amount)

        elif choice == "3":
            num = int(input("Enter account number: "))
            account = bank.find_account(num)
            if account:
                amount = float(input("Enter withdrawal amount: "))
                account.withdraw(amount)

        elif choice == "4":
            num = int(input("Enter account number: "))
            account = bank.find_account(num)
            if account:
                account.check_balance()

        elif choice == "5":
            from_num = int(input("From account number: "))
            to_num = int(input("To account number: "))
            amount = float(input("Amount to transfer: "))
            bank.transfer(from_num, to_num, amount)

        elif choice == "6":
            num = int(input("Enter account number: "))
            account = bank.find_account(num)
            if account:
                account.print_history()

        elif choice == "7":
            bank.list_accounts()

        elif choice == "8":
            num = int(input("Enter account number: "))
            new_name = input("Enter new owner name: ")
            bank.update_owner_name(num, new_name)

        elif choice == "9":
            num = int(input("Enter account number: "))
            bank.delete_account(num)

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid option, try again.")


if __name__ == "__main__":
    main()
