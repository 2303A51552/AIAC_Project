from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


orders = []

# give python code to PLACE ORDER
@app.route('/api/order', methods=['POST'])
def place_order():
    data = request.json
    data["status"] = "Pending"   # default status
    orders.append(data)
    return jsonify({"message": "Order placed successfully"})

# Give python code GET ALL ORDERS
@app.route('/api/orders', methods=['GET'])
def get_orders():
    return jsonify(orders)

# Give python code to UPDATE ORDER
@app.route('/api/order/<int:index>', methods=['PUT'])
def update_order(index):
    if index < len(orders):
        orders[index] = request.json
        return jsonify({"message": "Order updated"})
    return jsonify({"error": "Invalid index"}), 404

# give python code to DELETE ORDER
@app.route('/api/order/<int:index>', methods=['DELETE'])
def delete_order(index):
    if index < len(orders):
        orders.pop(index)
        return jsonify({"message": "Order deleted"})
    return jsonify({"error": "Invalid index"}), 404

# RUN SERVER
if __name__ == '__main__':
    app.run(debug=True)