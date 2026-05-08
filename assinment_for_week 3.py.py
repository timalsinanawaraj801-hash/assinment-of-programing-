#question no 5 student resource portel 

        def student_resource_portal():
                print("=== Student Resource Portal ===")
                print("Welcome! Please enter your detsails.")
                username = input("Username: ").strip()
            
        print("Circle Area Calculator")
        print()
        radius = float(input("Enter the radius of the circle: "))
        if radius < 0:
            print("❌ Error: Radius cannot be negative!")
        else:
            area = math.pi * radius ** 2 #(help from google)
            print(f" Results: ")
            print(f"Radius: {radius}")
            print(f"Area: {area:.2f} square units")
            print(f"Area (πr²): {math.pi:.2f} × {radius}² = {area:.2f}")
            
            print("\n" + "="*35)pssword = input("Password: ").strip()
        if
        username == "admin" and password == "ad123":
        print(" Access Granted: Faculty Dashboard")
elif:
username == "student" and password == "st2026":
print(" Access Granted:  Practice Questions")
else:
print(" Access Denied: Invalid credentials")


if __name__ == "__main__":
                student_resource_portal()
else:
            print('invilide candidate please try again')

#question no 6 for trafic light system



light = input("Enter light color (red/yellow/green): ").strip()

if light == "red":
    print("STOP")
elif light == "yellow":
    print("SLOW DOWN")
elif light == "green":

    print(" GO ")
else:
    print(" Invalid color!, please enter valid color")
#question no 6 foe seasions 

seasion_num = int(input("Enter a nmber 1-4: "))
match seasion_num:
    case 1:
        print("spring")
    case 2:
        print("summer")
    case 3:

        print(" autumn ")
    case 4:
        print('winter')
    case _:
        print(" UNKNOWN SEASION!, please enter valid SEASION")

#question 7 bank lone code 

print("=== Bank Loan Approval System ===")
age = int(input("Enter your age: "))
monthly_income = float(input("Enter your monthly income: "))
credit_score = int(input("Enter your credit score: "))

print("--- Approval Check ---")
approved = True
failed_conditions = []

if not (21 <= age <= 60):
    approved = False
    print("Age must be between 21 and 60")
    
if monthly_income < 30000:
    approved = False
    print("Monthly income must be at least 30,000")
    
if credit_score < 700:
    approved = False
    print("Credit score must be at least 700")

if approved:
    print(" LOAN APPROVED!")
else:
    print(" LOAN REJECTED!")
    print("Failed conditions:")
    for condition in failed_conditions:
        print(f"  • {condition}")


#question no 8 Movie Theatre Ticket Booking System
print("=== Movie Theatre Ticket Booking ===")
age = int(input("Enter your age: "))
has_membership = input("Do you have a membership card? (yes/no): ").upper() == 'yes'
print("--- Ticket Price Calculation ---")
if age < 12:
    price = 0
    print("Ticket Price: FREE for (Child under the age of 12)")
elif age <= 60:
    if has_membership:
        price = 150
        print("Ticket Price: Rs. 150 (Member discount)")
    else:
        price = 200
        print(" Ticket Price: Rs. 200 (Regular)")
else:  # age > 60
    price = 100
    print(" Ticket Price: Rs. 100 (Senior Citizen Discount)")

print("Total Amount to Pay: Rs. {price}")


#question no 9 Employee Bonus Calculator
print("Employee Bonus Calculator")
salary = float(input("Enter your annual salary: "))
years_of_service = int(input("Enter your years of service: "))

bonus = 0
if years_of_service > 5:
    bonus = salary * 0.05
    print(f" Eligible for 5% bonus!")
    print(f"Bonus Amount: Rs. {bonus:.2f}")
else:
    print(" Not eligible for bonus (Service ≤ 5 years)")

print(f"Net Bonus Amount: Rs. {bonus:.2f}")


#question no 10 Circle Area Calculator
 (help from google)
import math
print(" === Circle Area Calculator ===")
print()


radius = float(input("Enter the radius of the circle: "))


if radius < 0:
    print("Error: Radius cannot be negative!")
else:
    
    area = math.pi * radius ** 2
    
    
    print(f"Results:")
    print(f"Radius: {radius}")
    print(f"Area: {area:.2f} square units")
    print(f"Area (πr²): {math.pi:.2f} × {radius}² = {area:.2f}")
    
    print("\n" + "="*35)


#question num 11
print("Wage & Utility Calculator")
print("="*30)
print("11/14. Wages:")
age = int(input("Age: "))
gender = input("Gender(M/F): ")
days = int(input("Days: "))
if 18 <= age < 30:
    rate = 700 if gender=='M' else 750
elif 30 <= age <= 40:
    rate = 800 if gender=='M' else 850
total_wages = rate * days
print(f"Wages: Rs {total_wages}")

#question 12 - FizzBuzz
print("\n12. FizzBuzz:")
n = int(input("Number: "))
if n%3==0 and n%5==0: print("Fizz Buzz")
elif n%3==0: print("Fizz")
elif n%5==0: print("Buzz")
else: print(n)

#question num 13 - Electricity
print("\n13. Electricity Bill:")
u = int(input("Units: "))
if u<100:
    bill = u*5
elif u<=300:
    bill = 100*5 + (u-100)*8
else:
    bill = 100*5 + 200*8 + (u-300)*10
print(f"Bill: Rs {bill}")


#question 14 game code 
def rock_paper_scissors():
    print("Rock Paper Scissors - Player vs Player!")
    print("Enter 1=Rock, 2=Paper, 3=Scissors")
    
    player1_score = 0
    player2_score = 0
    
    while player1_score < 2 and player2_score < 2:
       
        p1 = int(input("Player 1 choice (1/2/3): "))
        
        p2 = int(input("Player 2 choice (1/2/3): "))
        
        if p1 == p2:
            print("Tie!")
        elif (p1 == 1 and p2 == 3) or (p1 == 2 and p2 == 1) or (p1 == 3 and p2 == 2):
            print("Player 1 Wins!")
            player1_score += 1
        else:
            print("Player 2 Wins!")
            player2_score += 1
        
        print(f"Score: P1={player1_score} P2={player2_score}\n")
    
    if player1_score == 2:
        print("Player 1 Wins the Game!")
    else:
        print("Player 2 Wins the Game!")



#question num 15. Positive Even/Odd
print("\n15. Even/Odd Checker:")
n = int(input("Number: "))
if n > 0:
    print(f"{n} is POSITIVE and {'EVEN' if n%2==0 else 'ODD'}")
else:
    print("NOT POSITIVE")

# question num 16. Discount
print("\n16. Discount Calculator:")
amount = float(input("Total Amount: "))
member = input("Member? (y/n): ").lower()=='y'

if amount > 1000:
    disc = 0.20 if member else 0.10
    final = amount * (1 - disc)
    print(f"Final: Rs {final:.2f} ({disc*100}% off)")
else:
    print(f"Final: Rs {amount:.2f} (no discount)")

#question num 17 calculatw weight in various planet
print("Interplanetary Weight Converter")
print("Planet Gravity Multipliers:")
print("1. Venus   (0.91)")
print("2. Mars    (0.38)")
print("3. Jupiter (2.34)")
print("4. Saturn  (1.06)")
print("5. Uranus  (0.89)")
print("6. Neptune (1.14)")
print()

earth_weight = float(input("Enter your Earth weight (kg): "))
planet_num = int(input("Enter planet number (1-6): "))

if planet_num == 1:
    gravity = 0.91
    planet = "Venus"
elif planet_num == 2:
    gravity = 0.38
    planet = "Mars"
elif planet_num == 3:
    gravity = 2.34
    planet = "Jupiter"
elif planet_num == 4:
    gravity = 1.06
    planet = "Saturn"
elif planet_num == 5:
    gravity = 0.89
    planet = "Uranus"
elif planet_num == 6:
    gravity = 1.14
    planet = "Neptune"
else:
    gravity = 1.0
    planet = "Earth (invalid choice)"

destination_weight = earth_weight * gravity

print("\n" + "="*40)
print(f"Earth Weight: {earth_weight} kg")
print(f"{planet} Gravity: {gravity}")
print(f"{planet} Weight: {destination_weight:.2f} kg")
print("="*40)

if destination_weight > earth_weight:
    print("You feel HEAVIER!")
elif destination_weight < earth_weight:
    print("You feel LIGHTER!")
else:
    print("oh your weight! is same")

#question num 18 

print("Enter marks out of 100 for 4 subjects:")

m1 = float(input("Subject 1: "))
m2 = float(input("Subject 2: "))
m3 = float(input("Subject 3: "))
m4 = float(input("Subject 4: "))

total = m1 + m2 + m3 + m4
percentage = total / 4

print("\n" + "="*30)
print(f"Total Marks: {total}/400")
print(f"Percentage: {percentage:.2f}%")

if percentage > 70:
    grade = "DISTINCTION"
elif percentage > 60:
    grade = "FIRST CLASS"
elif percentage > 40:
    grade = "PASS"
else:
    grade = "FAIL"

print(f"GRADE: {grade}")
print("="*30)

#question no 19

balance = 5000
correct_pin = 123

pin = int(input("Enter PIN: "))
if pin != correct_pin:
    print("Wrong PIN!")
else:
    print("PIN Correct! Welcome.")
    
    while True:
        print("\n--- ATM Menu ---")
        print("1. Withdraw")
        print("2. Check Balance")
        print("3. Exit")
        
        choice = int(input("Select (1-3): "))
        
        if choice == 1:
            amount = float(input("Enter amount: "))
            if amount <= balance:
                balance -= amount
                print(f"Withdrew Rs {amount}")
            else:
                print("Insufficient balance!")
                
        elif choice == 2:
            print(f"Balance: Rs {balance}")
            
        elif choice == 3:
            print("Thank you for visiting!")
            
            
        else:
            print("Invalid option!")
#question no 20 
def magic_forest():
    print("WELCOME TO THE MAGIC FOREST")

    direction = input("1. Go North or South? ").strip()

    if direction == 'south':
        print("DISPLAY: SOUTH. END.")
        print("GAME OVER")
        return
    elif direction == 'north':
        
        choice = input("2. Cross the river or follow the path? (cross/follow) ").strip().lower()
        if choice == 'cross':
            print("DISPLAY: CROSS THE RIVER. END.")
            print("GAME OVER")
            return
        elif choice == 'follow':
            
            creature = input("3. Choose fairy, ogre or elf? ").strip().lower()
            if creature == 'ogre':
                print("GAME OVER")
                return
            elif creature == 'fairy':
                print("YOU WIN")
                return
            elif creature == 'elf':
                print("DISPLAY: INVALID CHOICE. END.")
                print("GAME OVER")
                return
            else:
                print("DISPLAY: INVALID CHOICE. END.")
                print("GAME OVER")
                return
        else:
            print("DISPLAY: INVALID CHOICE. END.")
            print("GAME OVER")
            return
    else:
        print("DISPLAY: INVALID CHOICE. END.")
        print("GAME OVER")
        return


#question no 21

floor = input("User presses a floor number: ")
valid_floors = ['1', '2', '3', '4', '5'] 
            
if floor not in valid_floors:
                print("DISPLAY: INVALID FLOOreturn")
            
            
try:
                total_weight = float(input("Enter total weight in kg: "))
except ValueError:
                print("Invalid input for weight.")
                
            
max_weight = 500.0 
            
if total_weight > max_weight:
                print("DISPLAY: OVERWEIGHT. LIFT CANNOT MOVE")
                
            
            
door_status = input("Is the door closed? (yes/no): ").strip().lower()
            
if door_status not in ['yes', 'no']:
                print("Invalid input for door status.")
                
if door_status == 'no':
                print("DISPLAY: WARNING. CLOSE THE DOOR.")
                returnfloor_number=int(input('press the floor number: '))

#question no 21 requirment for login page 
first_name = input("First name: ")
last_name = input("Last name: ")
email = input("Email address: ")
re_email = input("Re-enter email address: ")
password = input("New password: ")

if first_name == "" or not first_name.isalpha():
    print("Error: First name must not be empty and contain letters only.")
elif last_name == "" or not last_name.isalpha():
    print("Error: Last name must not be empty and contain letters only.")
elif "@" not in email or "." not in email:
    print("Error: Email must contain '@' and '.'")
elif email != re_email:
    print("Error: Re-entered email does not match.")
elif len(password) < 6:
    print("Error: Password must be at least 6 characters.")
else:
    print("Account created successfully!")
