from flask import Flask, request, redirect, url_for

app = Flask(__name__)

# This is the variable that will store the name
stored_name = ""

# The Home page: Shows the form and handles the POST request
@app.route('/', methods=['GET', 'POST'])
def index():
    global stored_name
    if request.method == 'POST':
        # 1. Take in the name using a POST request
        stored_name = request.form.get('user_name')
        # 2. Redirect to the greeting page
        return redirect(url_for('greet'))
    
    # Matching your first screenshot (Welcome page)
    return '''
        <div style="text-align: center; margin-top: 100px; font-family: sans-serif;">
            <h1>Welcome</h1>
            <p>Please enter your name to receive a greeting.</p>
            <form method="POST">
                <input type="text" name="user_name" placeholder="Enter your name" required>
                <br><br>
                <button type="submit">Get Greeting</button>
            </form>
        </div>
    '''

# The Greeting page: Uses a GET request to show the data
@app.route('/greet', methods=['GET'])
def greet():
    # 3. Display the name in the redirected page
    # Matching your second screenshot (Greeting page)
    return f'''
        <div style="text-align: center; margin-top: 100px; font-family: sans-serif;">
            <h1>Hello, {stored_name}!</h1>
            <br>
            <a href="/">Go Back</a>
        </div>
    '''

if __name__ == '__main__':
    app.run(debug=True)
