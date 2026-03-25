from flask import Flask, request, jsonify

app = Flask(__name__)

users = []
id_counter = 1

# GET /users (search + sort)
@app.route('/users', methods=['GET'])
def get_users():
    result = users.copy()
    search = request.args.get('search')
    sort = request.args.get('sort')

    # Search
    if search:
        result = [u for u in result if search.lower() in u['name'].lower()]

    # Sort
    if sort:
        field, order = sort.split(':')
        result.sort(key=lambda x: x[field], reverse=(order == 'desc'))

    return jsonify(result)


# GET /users/<id>
@app.route('/users/<int:id>', methods=['GET'])
def get_user(id):
    user = next((u for u in users if u['id'] == id), None)
    if not user:
        return jsonify({"message": "User not found"}), 404
    return jsonify(user)


# POST /users
@app.route('/users', methods=['POST'])
def create_user():
    global id_counter
    data = request.json

    user = {
        "id": id_counter,
        "name": data.get("name"),
        "email": data.get("email")
    }

    users.append(user)
    id_counter += 1
    return jsonify(user), 201


# PUT /users/<id>
@app.route('/users/<int:id>', methods=['PUT'])
def update_user(id):
    data = request.json
    for user in users:
        if user['id'] == id:
            user['name'] = data.get("name", user['name'])
            user['email'] = data.get("email", user['email'])
            return jsonify(user)
    return jsonify({"message": "User not found"}), 404


# DELETE /users/<id>
@app.route('/users/<int:id>', methods=['DELETE'])
def delete_user(id):
    global users
    users = [u for u in users if u['id'] != id]
    return jsonify({"message": "User deleted"})


if __name__ == '__main__':
    app.run(debug=True)