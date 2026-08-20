"""Bank account management utilities."""

import json
import random
import string
from pathlib import Path


class Bank:
    """Manage bank account records."""

    database = 'data.json'

    @classmethod
    def load_data(cls):
        """Load account records from the database."""
        if Path(cls.database).exists():
            with open(cls.database, 'r', encoding='utf-8') as fs:
                return json.load(fs)
        return []

    @classmethod
    def save_data(cls, data):
        """Save account records to the database."""
        with open(cls.database, 'w', encoding='utf-8') as fs:
            json.dump(data, fs, indent=4)

    @classmethod
    def generate_account_number(cls):
        """Generate a random account number."""
        chars = random.choices(string.ascii_letters, k=3) + \
                random.choices(string.digits, k=3) + \
                random.choices("!@#$%^&*", k=1)
        random.shuffle(chars)
        return ''.join(chars)

    @classmethod
    def create_account(cls, name, age, email, pin):
        """Create a new bank account."""
        data = cls.load_data()
        if age < 18 or len(str(pin)) != 4:
            return None, "Age must be 18+ and PIN should be 4 digits"
        acc_no = cls.generate_account_number()
        user = {
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "accountNo.": acc_no,
            "balance": 0
        }
        data.append(user)
        cls.save_data(data)
        return user, "Account created successfully"

    @classmethod
    def find_user(cls, acc_no, pin):
        """Find an account by account number and PIN."""
        data = cls.load_data()
        for user in data:
            if user['accountNo.'] == acc_no and user['pin'] == pin:
                return user
        return None

    @classmethod
    def deposit(cls, acc_no, pin, amount):
        """Deposit money into an account."""
        data = cls.load_data()
        for user in data:
            if user['accountNo.'] == acc_no and user['pin'] == pin:
                if 0 < amount <= 10000:
                    user['balance'] += amount
                    cls.save_data(data)
                    return True, "Deposit successful"
                return False, "Amount must be between 1 and 10000"
        return False, "Invalid account or PIN"

    @classmethod
    def withdraw(cls, acc_no, pin, amount):
        """Withdraw money from an account."""
        data = cls.load_data()
        for user in data:
            if user['accountNo.'] == acc_no and user['pin'] == pin:
                if user['balance'] >= amount:
                    user['balance'] -= amount
                    cls.save_data(data)
                    return True, "Withdrawal successful"
                return False, "Insufficient balance"
        return False, "Invalid account or PIN"

    @classmethod
    def update_user(cls, acc_no, pin, name=None, email=None, new_pin=None):
        """Update the details of an account."""
        data = cls.load_data()
        for user in data:
            if user['accountNo.'] == acc_no and user['pin'] == pin:
                user['name'] = name or user['name']
                user['email'] = email or user['email']
                user['pin'] = int(new_pin) if new_pin else user['pin']
                cls.save_data(data)
                return True, "User details updated"
        return False, "User not found"

    @classmethod
    def delete_user(cls, acc_no, pin):
        """Delete an account by account number and PIN."""
        data = cls.load_data()
        for i, user in enumerate(data):
            if user['accountNo.'] == acc_no and user['pin'] == pin:
                data.pop(i)
                cls.save_data(data)
                return True, "Account deleted"
        return False, "Account not found"