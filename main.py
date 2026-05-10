from flask import Flask, request, render_template_string, make_response
import base64
import os

app = Flask(__name__)

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>Cookie Monster</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background-color: #f5f0e8;
        }
        h1 { color: #8B4513; }
        .cookie { font-size: 48px; }
        .vip {
            background-color: #fff3cd;
            border: 2px solid #ffc107;
            padding: 20px;
            border-radius: 10px;
        }
        .guest {
            background-color: #e9ecef;
            border: 2px solid #6c757d;
            padding: 20px;
            border-radius: 10px;
        }
        .flag {
            font-family: monospace;
            font-size: 20px;
            color: #dc3545;
            background-color: #f8d7da;
            padding: 10px;
            border-radius: 5px;
        }
        a {
            display: inline-block;
            padding: 10px 20px;
            background-color: #8B4513;
            color: white;
            text-decoration: none;
            border-radius: 5px;
            margin-top: 20px;
        }
        a:hover { background-color: #6B3410; }
    </style>
</head>
<body>
    <h1><span class="cookie">🍪</span> Cookie Monster Bakery</h1>

    {% if role == 'admin' %}
        <div class="vip">
            <h2>🎉 VIP Access Granted!</h2>
            <p>Welcome, <b>Administrator</b>!</p>
            <p>Here is your secret chocolate chip cookie recipe:</p>
            <div class="flag">{{ flag }}</div>
        </div>
    {% else %}
        <div class="guest">
            <h2>Welcome, {{ role }}!</h2>
            <p>You can only order oatmeal cookies. Sorry!</p>
            <p>Only <b>admin</b> can taste the chocolate chip secret cookie.</p>
        </div>
    {% endif %}

    <hr>
    <a href="/login">🍪 Login as guest</a>
</body>
</html>
'''


@app.route('/')
def index():
    auth_cookie = request.cookies.get('auth', '')

    if auth_cookie:
        try:
            decoded = base64.b64decode(auth_cookie).decode()
            role = decoded
        except:
            role = 'guest'
    else:
        role = 'guest'

    flag = os.environ.get('FLAG', 'HITS{test_flag}')
    return render_template_string(HTML, role=role, flag=flag)


@app.route('/login')
def login():
    resp = make_response('''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Login - Cookie Monster</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    max-width: 800px;
                    margin: 50px auto;
                    padding: 20px;
                    text-align: center;
                }
            </style>
        </head>
        <body>
            <h2>✅ Logged in as guest!</h2>
            <p>Redirecting to main page...</p>
            <a href="/">Go to main page</a>
            <script>setTimeout(function(){ window.location="/"; }, 2000);</script>
        </body>
        </html>
    ''')
    resp.set_cookie('auth', base64.b64encode(b'guest').decode())
    return resp


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)