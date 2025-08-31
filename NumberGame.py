
attempts_max = int(input("Please enter the max number of attempts: "))
attempts_count = 0
target_number = 57

def PlayGame(attempts_count, target_number):
    while(attempts_count < attempts_max):
        input_number = int(input("Please enter any number between 1 and 100: "))
        if(input_number < target_number):
            print("Your number is less than correct number, try again")
        elif(input_number > target_number):
            print("Your number is greater than correct number, try again")
        elif(input_number == target_number):
            print(f'Congratulation, you entered correct number {input_number}')
            return
        attempts_count+= 1
    print(f'Game Over, you have tried max {attempts_max} times')
    return

PlayGame(attempts_count, target_number)
