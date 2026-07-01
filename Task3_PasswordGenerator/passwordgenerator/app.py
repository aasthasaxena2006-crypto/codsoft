from flask import Flask, render_template, request
import random
import string

app = Flask(__name__)

def generate_password(length, use_uppercase=True, use_lowercase=True, use_digits=True, use_special=True):
    characters = ""
    
    if use_uppercase:
        characters += string.ascii_uppercase
    if use_lowercase:
        characters += string.ascii_lowercase
    if use_digits:
        characters += string.digits
    if use_special:
        characters += string.punctuation
    
    if not characters:
        raise ValueError("At least one character type must be selected")
    
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

@app.route('/', methods=['GET', 'POST'])
def home():
    password = None
    error = None
    
    if request.method == 'POST':
        try:
            length = int(request.form.get('length', 12))
            if length < 4:
                error = "Password length must be at least 4 characters."
            else:
                use_uppercase = request.form.get('uppercase') == 'on'
                use_lowercase = request.form.get('lowercase') == 'on'
                use_digits = request.form.get('digits') == 'on'
                use_special = request.form.get('special') == 'on'
                
                password = generate_password(length, use_uppercase, use_lowercase, use_digits, use_special)
        except ValueError:
            error = "Please enter a valid number for password length."
        except Exception as e:
            error = str(e)
    
    return render_template('index.html', password=password, error=error)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
