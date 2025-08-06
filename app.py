from flask import Flask, jsonify, request, abort

app = Flask(__name__)

# inmemory database
items = [
    {'id':1, "name":"Laptop", "price":50000},
    {'id':2, "name":"Mobile", "price":20000}
]

@app.route("/")
def home():
    return {"message": "Welcome to the API"}

# get all items
@app.route("/items", methods=["GET"])
def get_items():
    return jsonify(items)

# get items by id
@app.route("/items/<int:itemid>", methods=["GET"])
def get_item(itemid):
    item = next((i for i in items if i['id'] == itemid), None)
    if item:
        return jsonify(item)
    abort(404, description="Item not found!")
    
@app.route("/items", methods=["POST"])
def createitem():
    data = request.json
    if not data or "name" not in data or 'price' not in data:
        abort(400, description="Invalid data")
    newid = items[-1]['id']+1 if items else 1 
    item = {
        'id': newid,
        'name':request.json['name'],
        'price':request.json['price']
    }
    items.append(item)
    return jsonify(item), 201


@app.route('/item/<int:itemid>',methods = ['PUT'])
def update_item(itemid):
    item = next((i for i in items if i['id']==itemid),None)
    if item is None:
        abort(404)
    if not request.json:
        abort(400)
    item['name'] = request.json.get('name',item['name'])
    item['price'] = float(request.json.get('price',item['price']))
    return jsonify(item)

## DElete items
@app.route('/item/<int:itemid>', methods=['DELETE'])
def delete_item(itemid):
    item = next((i for i in items if i['id'] == itemid), None)
    if item is None:
        abort(404, description="Item not found!")
    items.remove(item)
    return jsonify({"message": f"Item with id {itemid} deleted successfully"}), 200


if __name__ == "__main__":
    app.run(debug=True)


# PS C:\Users\Ascendion\Documents\Lab\Flask_restapi> Invoke-RestMethod -Uri http://127.0.0.1:5000/items -Method POST -ContentType "application/json" -Body '{"name":"Headphones","price":3000}'