cal_limit = int(input("What is the max cal: "))

check_range = int(input("Do you want to find (1) only perfect value or (2) a calorie range and a perfect value? "))

while check_range != 1 and check_range != 2:
    print("Invalid choice. Please enter 1 or 2.")
    check_range = int(input("Do you want to find (1) only perfect value or (2) a calorie range and a perfect value? "))

cal1_name = input("What is the name of the first item ")
cal1 = int(input("How much cal is one serving of first item: "))
mult1 = float(input("How many grams is in one serving of the first item: "))


cal2_name = input("What is the name of the second item ")
cal2 = int(input("How much cal is one serving of second item: "))
mult2 = float(input("How many grams is in one serving of the second item: "))

max_cal1 = cal_limit // cal1
max_cal2 = cal_limit // cal2

if check_range == 1:
    max_score = 0
    best_item1_amount = 0
    best_item2_amount = 0

    for item1 in range(0, max_cal1 + 1):
        for item2 in range(0, max_cal2 + 1):
            total = (item1 * cal1) + (item2 * cal2)
            if total == cal_limit:
                temp_max = (item1 * mult1) + (item2 * mult2)
                print(f"Perfect amount is {item1} {cal1_name}(s) + {item2} {cal2_name}(s) = {total} calories")

                if temp_max > max_score:
                    max_score = temp_max
                    best_item1_amount = item1
                    best_item2_amount = item2

    if max_score > 0:
        print(f"\nBest combo in range by multiplier score: {best_item1_amount} {cal1_name}(s) + {best_item2_amount} {cal2_name}(s)")
    else:
        print(f"\nNo combination equals exactly {cal_limit} calories.")



elif check_range == 2:
    cal_range = int(input("What do you want the range of caloies to be offset?: "))
    upper_limit = cal_limit + cal_range
    lower_limit = cal_limit - cal_range

    max_score = 0
    best_item1_amount = 0
    best_item2_amount = 0

    for item1 in range(0, max_cal1+1):
        for item2 in range(0, max_cal2+1):
            total = (item1 * cal1) + (item2 * cal2)
            temp_max = (item1 * mult1) + (item2 * mult2)

            if total == cal_limit:
                print(f"Perfect amount is {item1} {cal1_name}(s) + {item2} {cal2_name}(s) = {total} calories")
            elif lower_limit <= total <= upper_limit:
                print(f"{item1} {cal1_name}(s) + {item2} {cal2_name}(s) = {total} calories")

                if temp_max > max_score:
                    max_score = temp_max
                    best_item1_amount = item1
                    best_item2_amount = item2
    print(f"\nBest combo in range by multiplier score: {best_item1_amount} {cal1_name}(s) + {best_item2_amount} {cal2_name}(s)")

