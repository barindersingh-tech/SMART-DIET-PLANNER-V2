import sqlite3
from db_config import get_connection
from flask import Flask, render_template, request, redirect, url_for, session
import pandas as pd
from diet_algo import knapsack, merge_sort, linear_search, meal_graph


app = Flask(__name__)
app.secret_key = "supersecretkey"

# ---------- HOME ----------
@app.route('/')
def home():
    return redirect(url_for('login'))

# ---------- LOGIN ----------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('diet.db')
        cursor = conn.cursor()

        cursor.execute("""
            SELECT username, account_type FROM users
            WHERE username = ? AND password = ?
        """, (username, password))
        user = cursor.fetchone()

        conn.close()

        if user:
            session['username'] = user[0]
            session['account_type'] = user[1]
            return redirect(url_for('diet_form'))
        else:
            return "Invalid credentials!"

    return render_template('login.html')
        


# ---------- REGISTER ----------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        conn = sqlite3.connect('diet.db')
        cursor = conn.cursor()

        data = (
            request.form['username'],
            request.form['password'],
            request.form['account_type'],
            request.form.get('payment_method'),
            request.form.get('veg_type'),
            request.form.get('allergies'),
            request.form.get('medical_conditions')
        )

        cursor.execute("""
            INSERT INTO users (username, password, account_type, payment_method, veg_type, allergies, medical_conditions)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, data)

        conn.commit()
        conn.close()
        return redirect(url_for('login'))
    return render_template('register.html')



# ---------- DIET FORM ----------
@app.route('/diet_form', methods=['GET', 'POST'])
def diet_form():
    if request.method == 'POST':
        session['weight'] = float(request.form['weight'])
        session['height'] = float(request.form['height'])
        session['goal_weight'] = float(request.form['goal_weight'])
        session['goal'] = request.form['goal']
        session['diet_type'] = request.form['diet_type']
        session['condition'] = request.form['condition']
        return redirect(url_for('planner'))
    return render_template('diet_form.html')


# ---------- PLANNER ----------
@app.route('/planner')
def planner():
    df = pd.read_csv('diet_data.csv')
    goal = session['goal']
    diet_type = session['diet_type']
    condition = session['condition']
    account_type = session['account_type']
    weight = session['weight']
    height = session['height']
    goal_weight = session['goal_weight']

    # ---------- BMI Calculation ----------
    bmi = round(weight / ((height / 100) ** 2), 2)
    if bmi < 18.5:
        bmi_status = "Underweight"
    elif 18.5 <= bmi < 24.9:
        bmi_status = "Normal"
    elif 25 <= bmi < 29.9:
        bmi_status = "Overweight"
    else:
        bmi_status = "Obese"

    # ---------- Calorie Calculation ----------
    bmr = (10 * weight) + (6.25 * height) - (5 * 25) + 5  # assuming age 25, male
    calories = bmr * 1.55
    if goal == "lose":
        calories -= 500
    elif goal == "gain":
        calories += 500
    calories = int(calories)

    # ---------- Filter Meals ----------
    filtered = df[(df['goal'] == goal) & (df['diet_type'] == diet_type)]
    meals_list = filtered.to_dict('records')

    # Apply Merge Sort (by calories)
    sorted_meals = merge_sort(meals_list, 'calories')

    # Apply Knapsack (select meals under calorie limit)
    plan = knapsack(sorted_meals, 2000 if account_type == 'premium' else 1000)

    # Linear Search example
    found_snack = linear_search(plan, "Snack")

    # Graph of meal flow
    graph = meal_graph(plan)

    # Calculate total calories from selected plan
    total_calories = sum(int(m['calories']) for m in plan)

    # ---------- Organize Meals by Type ----------
    meals = {}
    for meal in plan:
        mtype = meal['meal_type']
        if mtype not in meals:
            meals[mtype] = []
        meals[mtype].append(meal['meal'])

    # ---------- SAVE MEAL PLAN TO DATABASE ----------
    try:
        conn = sqlite3.connect("diet.db")
        cursor = conn.cursor()

        # Get the logged-in user's ID
        username = session['username']
        cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
        user = cursor.fetchone()

        if user:
            user_id = user[0]

            for meal_type, items in meals.items():
                for item in items:
                    cursor.execute("""
                        INSERT INTO diet_plans (user_id, meal_type, meal, calories)
                        VALUES (?, ?, ?, ?)
                    """, (user_id, meal_type, item, 250))  # Example calorie value

        conn.commit()
        print("✅ Meal plan saved successfully in the database!")

    except Exception as e:
        print("❌ Error saving meal plan:", e)

    finally:
        conn.close()

    # ---------- Render Template ----------
    return render_template(
        'planner.html',
        meals=meals,
        calories=total_calories,
        account_type=account_type,
        bmi=bmi,
        bmi_status=bmi_status,
        goal=goal,
        found_snack=found_snack,
        graph=graph
    )


if __name__ == '__main__':
    app.run(debug=True)
