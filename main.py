from pyscript import display, document 

def intrams_checker(e):
    document.getElementById('output').innerHTML = ' '
    document.getElementById('image').innerHTML = ' '
    
    registration = document.querySelector('input[name="registration"]:checked').value
    clearance = document.querySelector('input[name="clearance"]:checked').value
    level = document.getElementById('level').value

    if registration != 'registered':
        display(f'Not eligible(｡ᵕ ◞ _◟): You are not yet registered for Intrams૮◞ ‸ ◟ ა. Contact Mr. Mariano and adviser.ᐟ.ᐟ', target='output')
    elif clearance != 'cleared':
        display(f'Not eligible(｡ᵕ ◞ _◟): You need a medical clearance૮◞ ‸ ◟ ა. Please go to the clinic.ᐟ.ᐟ', target='output')
    elif level == '7emerald':
        display(f'Your team is Green Hornets(˶˃ ᵕ ˂˶)!', target='output')
        document.getElementById('image').innerHTML ='<img src="green hornets.jpg" class="img-fluid" alt="7 Emerald Team">'
    elif level == '7ruby':
        display(f'Your team is Yellow Tigers(˶˃ ᵕ ˂˶)!', target='output')
        document.getElementById('image').innerHTML ='<img src="yellow tigers.jpg" class="img-fluid" alt="7 Ruby Team">'
    elif level == '8emerald':
        display(f'Your team is Red Bulldogs(˶˃ ᵕ ˂˶)!', target='output')
        document.getElementById('image').innerHTML ='<img src="red bulldogs.jpg" class="img-fluid" alt="8 Emerald Team">'
    elif level == '8ruby':
        display(f'Your team is Blue Bears(˶˃ ᵕ ˂˶)!', target='output')
        document.getElementById('image').innerHTML ='<img src="blue bears.jpg" class="img-fluid" alt="8 Ruby Team">'
    elif level == '9emerald':
        display(f'Your team is Red Bulldogs(˶˃ ᵕ ˂˶)!', target='output')
        document.getElementById('image').innerHTML ='<img src="red bulldogs.jpg" class="img-fluid" alt="9 Emerald Team">'
    elif level == '9ruby':
        display(f'Your team is Blue Bears(˶˃ ᵕ ˂˶)!', target='output')
        document.getElementById('image').innerHTML ='<img src="blue bears.jpg" class="img-fluid" alt="9 Ruby Team">'
    elif level == '10emerald':
        display(f'Your team is Green Hornets(˶˃ ᵕ ˂˶)!', target='output')
        document.getElementById('image').innerHTML ='<img src="green hornets.jpg" class="img-fluid" alt="10 Emerald Team">'
    elif level == '10ruby':
        display(f'Your team is Yellow Tigers(˶˃ ᵕ ˂˶)!', target='output')
        document.getElementById('image').innerHTML ='<img src="yellow tigers.jpg" class="img-fluid" alt="10 Ruby Team">'