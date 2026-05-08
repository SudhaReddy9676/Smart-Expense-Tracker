from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow React to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Temporary storage (for learning)
expenses = []
id_counter = 1


# ---------------- ADD EXPENSE ----------------
@app.post("/add-expense")
def add_expense(title: str, amount: float, category: str, date: str):
    global id_counter

    expense = {
        "id": id_counter,
        "title": title,
        "amount": amount,
        "category": category,
        "date": date
    }

    expenses.append(expense)
    id_counter += 1

    return {"message": "Expense added successfully"}


# ---------------- GET EXPENSES ----------------
@app.get("/expenses")
def get_expenses():
    return expenses


# ---------------- DELETE EXPENSE ----------------
@app.delete("/delete-expense/{expense_id}")
def delete_expense(expense_id: int):

    global expenses
    expenses = [exp for exp in expenses if exp["id"] != expense_id]

    return {"message": "Expense deleted successfully"}


# ---------------- UPDATE EXPENSE ----------------
@app.put("/update-expense/{expense_id}")
def update_expense(expense_id: int, title: str, amount: float, category: str, date: str):

    for expense in expenses:
        if expense["id"] == expense_id:
            expense["title"] = title
            expense["amount"] = amount
            expense["category"] = category
            expense["date"] = date

            return {"message": "Expense updated successfully"}

    return {"message": "Expense not found"}