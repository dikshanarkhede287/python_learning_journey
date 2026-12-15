
# Topic: Loops and List Comprehension

# Problem 1: Lucky Number
# Concept: For Loop, If Condition, Modulus Operator

# A lucky list contains at least one number divisible by 7.

def has_lucky_number(nums):

    # Check every number in the list.
    for num in nums:

        # Check whether the number is divisible by 7.
        if num % 7 == 0:
            return True

    # Return False if no number is divisible by 7.
    return False

# the second return should be outside the loop . because the interpretor lefts the code at first return .



# Problem 2: Elementwise Greater Than
# Concept: List Comprehension, Comparison Operator


# Return True if an element is greater than the threshold.
# Otherwise, return False.

def elementwise_greater_than(L, thresh):

    # List comprehension checks each element in the list.
    return [i > thresh for i in L]

#it uses bool 



# Problem 3: Check Consecutive Meals
# Concept: For Loop, Range(), List Indexing


# Return True if the same meal is served on two
# consecutive days. Otherwise, return False.

def menu_is_boring(meals):

    # Check each meal against the meal on the next day.
    for i in range(len(meals) - 1):

        # Compare the current meal with the next meal.
        if meals[i] == meals[i + 1]:
            return True

    # Return False if no consecutive meals are repeated.
    return False

#meals have string in it so we use len . and -1 because last meal does not have a i+1
#meals[i] is to access the element at index i



# Problem 4: Estimate Average Slot Payout
# Concept: For Loop, Range(), Accumulator, Average


# Run the slot machine multiple times and calculate
# the average net profit per run.

def estimate_average_slot_payout(n_runs):

    # Store the total payout from all runs.
    total_payout = 0

    # Run the slot machine n_runs times.
    for i in range(n_runs):

        # Play the slot machine and add its result
        # to the total payout.
        total_payout += play_slot_machine()

    # Calculate and return the average payout.
    return total_payout / n_runs


# NOTE:
# this exercise is from kaggle python 
