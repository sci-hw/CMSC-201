import itertools

# --- Input target calories ---
cal_limit = int(input("What is the max cal: "))

# --- Choose mode ---
check_range = int(input("Do you want to find (1) only perfect value or (2) a calorie range and a perfect value? "))
while check_range != 1 and check_range != 2:
    print("Invalid choice. Please enter 1 or 2.")
    check_range = int(input("Do you want to find (1) only perfect value or (2) a calorie range and a perfect value? "))

# --- Number of items ---
num_items = int(input("How many items do you want to compare? "))

# --- Collect items info ---
item_names = []
item_cals = []
item_amounts = []  # actual serving amounts

for i in range(num_items):
    name = input(f"Name of item {i+1}: ")
    cal = int(input(f"Calories per serving of {name}: "))
    amount = float(input(f"Amount per serving of {name} (e.g., cups, pieces): "))
    
    item_names.append(name)
    item_cals.append(cal)
    item_amounts.append(amount)

# --- Compute max servings for each item ---
max_servings = [cal_limit // cal for cal in item_cals]

# --- Initialize tracking for best combo ---
max_score = 0
best_combo = [0] * num_items

# --- If using a range ---
if check_range == 2:
    cal_range = int(input("What do you want the range of calories to be offset?: "))
    upper_limit = cal_limit + cal_range
    lower_limit = cal_limit - cal_range
else:
    upper_limit = lower_limit = cal_limit  # perfect value mode

# --- Generate all combinations ---
ranges = [range(ms + 1) for ms in max_servings]
found_any = False

for combo in itertools.product(*ranges):
    total_cal = sum(combo[i] * item_cals[i] for i in range(num_items))
    total_score = sum(combo[i] * item_amounts[i] for i in range(num_items))  # now using amount

    if lower_limit <= total_cal <= upper_limit:
        found_any = True
        # Print all combos in range
        combo_str = ", ".join(f"{combo[i]} {item_names[i]}" for i in range(num_items))
        if total_cal == cal_limit:
            print(f"Perfect combo: {combo_str} = {total_cal} calories")
        else:
            print(f"{combo_str} = {total_cal} calories")
        
        # Track best combo by score (sum of amounts)
        if total_score > max_score:
            max_score = total_score
            best_combo = combo

# --- Print best combo ---
if found_any and max_score > 0:
    best_combo_str = ", ".join(f"{best_combo[i]} {item_names[i]}" for i in range(num_items))
    print(f"\nBest combo by total amount: {best_combo_str} with total amount {max_score}")
elif not found_any:
    print("\nNo combination fits within the target calories or range.")
