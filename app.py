import streamlit as st
import json
import random
import string
from pathlib import Path

DATABASE="data.json"

def load_data():
    if Path(DATABASE).exists():
        with open(DATABASE) as f:
            return json.load(f)
    return []

def save_data(data):
    with open(DATABASE,"w") as f:
        json.dump(data,f,indent=4)

data=load_data()

def generate_account():
    alpha=random.choices(string.ascii_letters,k=3)
    num=random.choices(string.digits,k=3)
    sp=random.choice("!@$%^&*")
    acc=alpha+num+[sp]
    random.shuffle(acc)
    return "".join(acc)

st.title("🏦 Smart Bank System")

menu=st.sidebar.selectbox("Menu",
["Create Account","Login"])

# ---------------- CREATE ACCOUNT ----------------

if menu=="Create Account":

    st.header("Create New Account")

    name=st.text_input("Name")
    age=st.number_input("Age",min_value=1)
    email=st.text_input("Email")
    pin=st.text_input("4 Digit PIN",type="password")

    if st.button("Create Account"):

        if age<18 or len(pin)!=4:
            st.error("Age must be 18+ and PIN must be 4 digits")

        else:
            acc=generate_account()

            user={
                "name":name,
                "age":age,
                "email":email,
                "pin":int(pin),
                "accountnumber":acc,
                "balance":0,
                "transactions":[]
            }

            data.append(user)
            save_data(data)

            st.success("Account Created")
            st.write("Your Account Number:",acc)

# ---------------- LOGIN ----------------

elif menu=="Login":

    st.header("Account Login")

    acc=st.text_input("Account Number")
    pin=st.text_input("PIN",type="password")

    if st.button("Login"):

        user=[i for i in data if i["accountnumber"]==acc and i["pin"]==int(pin)]

        if not user:
            st.error("Invalid login")

        else:

            user=user[0]
            st.success("Login Successful")

            option=st.selectbox("Select Action",
            ["Deposit","Withdraw","Check Balance","Transaction History"])

            # Deposit
            if option=="Deposit":

                amount=st.number_input("Amount",min_value=1)

                if st.button("Deposit Money"):

                    user["balance"]+=amount

                    user["transactions"].append({
                        "type":"deposit",
                        "amount":amount
                    })

                    save_data(data)

                    st.success("Money Deposited")

            # Withdraw
            elif option=="Withdraw":

                amount=st.number_input("Amount",min_value=1)

                if st.button("Withdraw Money"):

                    if user["balance"]<amount:
                        st.error("Insufficient Balance")

                    else:
                        user["balance"]-=amount

                        user["transactions"].append({
                            "type":"withdraw",
                            "amount":amount
                        })

                        save_data(data)

                        st.success("Money Withdrawn")

            # Balance
            elif option=="Check Balance":

                st.info(f"Your Balance: ₹{user['balance']}")

            # History
            elif option=="Transaction History":

                st.write(user["transactions"])