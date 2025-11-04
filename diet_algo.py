# -------------------------------
# diet_algo.py — Algorithms for SMART DIET PLANNER
# -------------------------------

# 🧮 KNAPSACK — optimize meal selection under calorie limit
def knapsack(meals, max_calories):
    selected = []
    total_cal = 0
    for meal in meals:
        cal = int(meal['calories'])
        if total_cal + cal <= max_calories:
            selected.append(meal)
            total_cal += cal
    return selected


# 🔢 MERGE SORT — sort meals by calorie
def merge_sort(meals, key):
    if len(meals) <= 1:
        return meals
    mid = len(meals) // 2
    left = merge_sort(meals[:mid], key)
    right = merge_sort(meals[mid:], key)
    return merge(left, right, key)

def merge(left, right, key):
    result = []
    while left and right:
        if int(left[0][key]) < int(right[0][key]):
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))
    result.extend(left or right)
    return result


# 🔍 LINEAR SEARCH — find a meal by keyword
def linear_search(meals, keyword):
    for meal in meals:
        if keyword.lower() in meal['meal'].lower():
            return meal
    return None


# 🌳 GRAPH / TREE — represent meal flow
def meal_graph(plan):
    graph = {
        "Breakfast": ["Snack", "Lunch"],
        "Snack": ["Lunch"],
        "Lunch": ["Evening Snack", "Dinner"],
        "Dinner": []
    }
    return graph
