from flask import Flask, request, jsonify
from rdbms.storage import load, save
from rdbms.executor import Executor

app = Flask(__name__)

db = load()
executor = Executor(db)

# Create table once
executor.execute("CREATE TABLE users (id INT PRIMARY, name TEXT)")

@app.route("/users", methods=["POST"])
def create_user():
    data = request.json
    executor.execute(
        f"INSERT INTO users VALUES ({data['id']}, '{data['name']}')"
    )
    save(db)
    return {"status": "created"}

@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(executor.execute("SELECT * FROM users"))

if __name__ == "__main__":
    app.run(debug=True)
