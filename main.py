import time
initial_max_var = int(input("Enter a max num: "))
max_var = initial_max_var
min_var = 0
user_num = int(input("enter a num: "))
guess_count = 0
start_time = time.perf_counter()

while True:
    guess = round(((min_var + max_var)/2))
    guess_count = guess_count + 1
    print("Guess number: " + str(guess_count))
    if guess == user_num:
        break
    elif min_var == max_var - 1:
        guess = max_var
        break
    elif guess > user_num:
        max_var = guess
        print(guess)
        
    elif guess < user_num:
        min_var = guess
        print(guess)
        
end_time = time.perf_counter()
        
print("Your number is " + str(guess))
print("It took me " + str(guess_count) + " times." + "I did it in: " + str(end_time-start_time) + " seconds." )
binary_guess = guess_count
