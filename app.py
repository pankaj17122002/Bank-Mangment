"""Streamlit interface for the bank management application."""

import streamlit as st

from hello import Bank


st.set_page_config(
    page_title="Simple Bank App",
    layout="centered",
)

st.title("🏦 Welcome to Streamlit Bank")


menu_options = [
    "Create Account",
    "Deposit",
    "Withdraw",
    "Show Details",
    "Update Info",
    "Delete Account",
]

menu = st.sidebar.selectbox(
    "Choose Action",
    menu_options,
)


# ---------------- CREATE ACCOUNT ----------------

if menu == "Create Account":

    st.subheader("Create New Account")

    name = st.text_input("Your Name")

    age = st.number_input(
        "Your Age",
        min_value=0,
        step=1,
    )

    email = st.text_input("Your Email")

    pin = st.text_input(
        "4-digit PIN",
        type="password",
    )

    if st.button("Create"):

        if not name or not email or not pin:
            st.warning("Fill all fields")

        elif not pin.isdigit() or len(pin) != 4:
            st.warning("PIN must be exactly 4 digits")

        elif age < 18:
            st.warning("You must be 18 or older")

        else:

            user, msg = Bank.create_account(
                name,
                int(age),
                email,
                int(pin),
            )

            if user:
                st.success(msg)
                st.info(
                    f"Your Account Number: {user['accountNo.']}"
                )
            else:
                st.error(msg)


# ---------------- DEPOSIT ----------------

elif menu == "Deposit":

    st.subheader("Deposit Money")

    acc_no = st.text_input("Account Number")

    pin = st.text_input(
        "PIN",
        type="password",
    )

    amount = st.number_input(
        "Amount",
        min_value=1,
        step=1,
    )

    if st.button("Deposit"):

        if not acc_no or not pin:
            st.warning("Enter account number and PIN")

        elif not pin.isdigit():
            st.warning("PIN must contain only numbers")

        else:

            success, msg = Bank.deposit(
                acc_no,
                int(pin),
                int(amount),
            )

            if success:
                st.success(msg)
            else:
                st.error(msg)


# ---------------- WITHDRAW ----------------

elif menu == "Withdraw":

    st.subheader("Withdraw Money")

    acc_no = st.text_input("Account Number")

    pin = st.text_input(
        "PIN",
        type="password",
    )

    amount = st.number_input(
        "Amount",
        min_value=1,
        step=1,
    )

    if st.button("Withdraw"):

        if not acc_no or not pin:
            st.warning("Enter account number and PIN")

        elif not pin.isdigit():
            st.warning("PIN must contain only numbers")

        else:

            success, msg = Bank.withdraw(
                acc_no,
                int(pin),
                int(amount),
            )

            if success:
                st.success(msg)
            else:
                st.error(msg)


# ---------------- SHOW DETAILS ----------------

elif menu == "Show Details":

    st.subheader("Account Details")

    acc_no = st.text_input("Account Number")

    pin = st.text_input(
        "PIN",
        type="password",
    )

    if st.button("Show"):

        if not acc_no or not pin:
            st.warning("Enter account number and PIN")

        elif not pin.isdigit():
            st.warning("PIN must contain only numbers")

        else:

            user = Bank.find_user(
                acc_no,
                int(pin),
            )

            if user:
                st.json(user)
            else:
                st.error("No account found")


# ---------------- UPDATE INFO ----------------

elif menu == "Update Info":

    st.subheader("Update Your Info")

    acc_no = st.text_input("Account Number")

    pin = st.text_input(
        "Current PIN",
        type="password",
    )

    name = st.text_input(
        "New Name (Optional)"
    )

    email = st.text_input(
        "New Email (Optional)"
    )

    new_pin = st.text_input(
        "New PIN (Optional)",
        type="password",
    )

    if st.button("Update"):

        if not acc_no or not pin:
            st.warning(
                "Account number and current PIN are required"
            )

        elif not pin.isdigit():
            st.warning(
                "Current PIN must contain only numbers"
            )

        elif new_pin and (
            not new_pin.isdigit()
            or len(new_pin) != 4
        ):
            st.warning(
                "New PIN must be exactly 4 digits"
            )

        else:

            success, msg = Bank.update_user(
                acc_no,
                int(pin),
                name,
                email,
                new_pin,
            )

            if success:
                st.success(msg)
            else:
                st.error(msg)


# ---------------- DELETE ACCOUNT ----------------

elif menu == "Delete Account":

    st.subheader("Delete Account")

    acc_no = st.text_input("Account Number")

    pin = st.text_input(
        "PIN",
        type="password",
    )

    if st.button("Delete"):

        if not acc_no or not pin:
            st.warning(
                "Enter account number and PIN"
            )

        elif not pin.isdigit():
            st.warning(
                "PIN must contain only numbers"
            )

        else:

            success, msg = Bank.delete_user(
                acc_no,
                int(pin),
            )

            if success:
                st.success(msg)
            else:
                st.error(msg)