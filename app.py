import streamlit as st
import json
from pathlib import Path
import random
import string

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="My Bank", page_icon="🏦", layout="centered")

# ---------------- DATABASE ----------------
DATABASE = "data.json"

if Path(DATABASE).exists():
    with open(DATABASE) as f:
        data = json.load(f)
else:
    data = []

def update():
    with open(DATABASE, "w") as f:
        json.dump(data, f)

def generate_acc():
    digits = random.choices(string.digits, k=4)
    alpha = random.choices(string.ascii_letters, k=4)
    acc = digits + alpha
    random.shuffle(acc)
    return "".join(acc)

# ---------------- UI DESIGN ----------------
st.markdown(
    """
    <h1 style='text-align: center; color: #4CAF50;'>🏦 Secure Bank System</h1>
    """,
    unsafe_allow_html=True,
)

menu = st.sidebar.selectbox(
    "Select Operation",
    [
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "Check Details",
        "Update Details",
        "Delete Account",
    ],
)

# ---------------- CREATE ACCOUNT ----------------
if menu == "Create Account":
    st.subheader("📝 Create New Account")

    with st.form("create_form"):
        name = st.text_input("Name")
        age = st.number_input("Age", min_value=1)
        phone = st.text_input("Phone (10 digits)")
        email = st.text_input("Email")
        pin = st.text_input("4 Digit PIN", type="password")

        submitted = st.form_submit_button("Create Account")

        if submitted:
            if age > 18 and len(pin) == 4 and len(phone) == 10:
                info = {
                    "name": name,
                    "age": age,
                    "phone": phone,
                    "email": email,
                    "pin": int(pin),
                    "account_no": generate_acc(),
                    "balance": 0,
                }
                data.append(info)
                update()
                st.success("✅ Account Created Successfully!")
                st.info(f"Your Account Number: {info['account_no']}")
            else:
                st.error("❌ Invalid Details!")

# ---------------- DEPOSIT ----------------
elif menu == "Deposit Money":
    st.subheader("💰 Deposit Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Deposit"):
        user = next((u for u in data if u["account_no"] == acc and u["pin"] == int(pin)), None)
        if user:
            user["balance"] += amount
            update()
            st.success("✅ Amount Deposited!")
        else:
            st.error("❌ User Not Found!")

# ---------------- WITHDRAW ----------------
elif menu == "Withdraw Money":
    st.subheader("💸 Withdraw Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Withdraw"):
        user = next((u for u in data if u["account_no"] == acc and u["pin"] == int(pin)), None)
        if user:
            if user["balance"] >= amount:
                user["balance"] -= amount
                update()
                st.success("✅ Amount Withdrawn!")
            else:
                st.warning("⚠ Insufficient Balance!")
        else:
            st.error("❌ User Not Found!")

# ---------------- DETAILS ----------------
elif menu == "Check Details":
    st.subheader("📄 Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Check"):
        user = next((u for u in data if u["account_no"] == acc and u["pin"] == int(pin)), None)
        if user:
            st.success("✅ Account Found")
            st.json(user)
        else:
            st.error("❌ User Not Found!")

# ---------------- UPDATE ----------------
elif menu == "Update Details":
    st.subheader("✏ Update Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Load Details"):
        user = next((u for u in data if u["account_no"] == acc and u["pin"] == int(pin)), None)
        if user:
            new_name = st.text_input("New Name", user["name"])
            new_phone = st.text_input("New Phone", user["phone"])
            new_email = st.text_input("New Email", user["email"])
            new_pin = st.text_input("New PIN", value=str(user["pin"]), type="password")

            if st.button("Save Changes"):
                user["name"] = new_name
                user["phone"] = new_phone
                user["email"] = new_email
                user["pin"] = int(new_pin)
                update()
                st.success("✅ Details Updated!")
        else:
            st.error("❌ User Not Found!")

# ---------------- DELETE (BOOLEAN POPUP) ----------------
elif menu == "Delete Account":
    st.subheader("🗑 Delete Account")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete"):
        user = next((u for u in data if u["account_no"] == acc and u["pin"] == int(pin)), None)

        if user:
            confirm = st.radio("Are you sure?", ["No", "Yes"])

            if confirm == "Yes":
                data.remove(user)
                update()
                st.success("✅ Account Deleted Successfully!")
            else:
                st.info("Operation Cancelled")
        else:
            st.error("❌ User Not Found!")

