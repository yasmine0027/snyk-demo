from flask import Flask
API_KEY = "sk_test_51Mx82uFJg9kL2pQ7wX4zR8vN3mB6cT1"
app = Flask(__name__)
@app.route("/")
def home():
return "Bonjour, Caplogy !"
if __name__ == "__main__":
app.run(debug=True)
