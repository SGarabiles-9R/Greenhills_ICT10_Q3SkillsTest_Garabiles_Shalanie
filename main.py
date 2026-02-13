from pyscript import display, document

def checking_account(e):
# first validate the form into variables

    username = document.getElementById("username").value
    password = document.getElementById("password").value
    result = document.getElementById("output")
    document.getElementById("output").innerHTML = ""

    if len(username) >= 7: # len means number of characters
        if len(password) >= 10:

            has_letter = False
            has_number = False

            for char in password: #meaning specifying the password part

                if char.isalpha(): # isalpha checks if its part of the alphabet, other than numbers and characters
                    has_letter = True 

                if char.isdigit(): # same as before but numbers
                    has_number = True

            if has_letter and has_number:  
                display(f'Congratulations! you now have an account', target='output')

            else: 
                display(f'Password must contain atleast a number and letter', target='output')
        else:
            display(f'Password must contain 10 characters', target='output')
    else:
        display(f'Username must be atleast 7 characters long', target='output')
                
