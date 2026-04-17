# from flask import Flask
# app = Flask(__name__)

# @app.route('/')
# def hello_world():
#     return 'Hello World from Flask!'    

# if __name__ == '__main__':
#     app.run()








'''
Explanation:

Flask(__name__) creates the Flask application
@app.route('/') connects the home URL (/) to a function
The function returns text shown in the browser
app.run() starts the local server

'''

# from flask import Flask, request, render_template

# app = Flask(__name__)

# @app.route('/login', methods=['GET', 'POST'])
# def login():
#     if request.method == 'POST':
#         name = request.form['username']
#         return f"Hello {name}, POST request received"
#     return render_template('name.html')

# if __name__ == '__main__':
#     app.run(debug=True)




















# from flask import Flask, request

# app = Flask(__name__)

# @app.route('/products', methods=['GET'])
# def get_products():
#    category = request.args.get('category')
#    brand = request.args.get('brand')
#    sort = request.args.get('sort')
#    return {
#        "category": category,
#        "brand": brand,
#        "sort": sort
#    }
# if __name__ == '__main__':
#    app.run(debug=True)


# from flask import Flask, request

# app = Flask(__name__)

# @app.route('/products', methods=['GET'])
# def get_products():
#     """
#     GET /products endpoint.

#     This API retrieves optional query parameters from the URL and returns them
#     in JSON format. It is commonly used for filtering and sorting product lists.

#     Query Parameters:
#         category (str, optional): Filter products by category.
#             Example: /products?category=electronics
#         brand (str, optional): Filter products by brand.
#             Example: /products?brand=apple
#         sort (str, optional): Sort products by criteria such as 'price' or 'rating'.
#             Example: /products?sort=price

#     Returns:
#         dict: A dictionary containing the values of the provided query parameters.
#               If a parameter is not provided, its value will be `None`.

#     Example Usage:
#         GET /products?category=electronics&brand=apple&sort=price

#         Response:
#         {
#             "category": "electronics",
#             "brand": "apple",
#             "sort": "price"
#         }
#     """
#     category = request.args.get('category')
#     brand = request.args.get('brand')
#     sort = request.args.get('sort')
    
#     return {
#         "category": category,
#         "brand": brand,
#         "sort": sort
#     }



# if __name__ == '__main__':
#     app.run(debug=True)


# from flask import Flask, request, jsonify

# app = Flask(__name__)

# # Simple in-memory list to store products
# products = []

# @app.route('/products', methods=['POST'])
# def add_product():
#     """
#     Simple POST endpoint to add a new product.

#     Expected JSON Body:
#     {
#         "name": "Laptop",
#         "category": "electronics",
#         "price": 50000
#     }
#     """

#     data = request.get_json()

#     # Directly append data to list
#     products.append(data)

#     return jsonify({
#         "message": "Product added successfully",
#         "product": data
#     }), 201

# @app.route('/products', methods=['GET'])
# def get_all_products():
#     """
#     Simple GET endpoint to return all products.
#     """
#     return jsonify(products), 200

# if __name__ == '__main__':
#     app.run(debug=True)

from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory products list
products = []
next_id = 1


# -----------------------------------------------
# CREATE - POST
# -----------------------------------------------
@app.route('/products', methods=['POST'])
def add_product():
    global next_id
    data = request.get_json()

    product = {
        "id": next_id,
        "name": data.get("name"),
        "category": data.get("category"),
        "price": data.get("price")
    }

    products.append(product)
    next_id += 1

    return jsonify({"message": "Product added", "product": product}), 201


# -----------------------------------------------
# READ ALL - GET
# -----------------------------------------------
@app.route('/products', methods=['GET'])
def get_all_products():
    return jsonify(products), 200


# -----------------------------------------------
# READ ONE - GET by ID
# -----------------------------------------------
@app.route('/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    for p in products:
        if p["id"] == product_id:
            return jsonify(p), 200
    return jsonify({"error": "Product not found"}), 404


# -----------------------------------------------
# UPDATE - PUT
# -----------------------------------------------
@app.route('/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    data = request.get_json()

    for p in products:
        if p["id"] == product_id:
            p["name"] = data.get("name", p["name"])
            p["category"] = data.get("category", p["category"])
            p["price"] = data.get("price", p["price"])
            return jsonify({"message": "Product updated", "product": p}), 200

    return jsonify({"error": "Product not found"}), 404


# -----------------------------------------------
# DELETE - DELETE
# -----------------------------------------------
@app.route('/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    for p in products:
        if p["id"] == product_id:
            products.remove(p)
            return jsonify({"message": "Product deleted"}), 200

    return jsonify({"error": "Product not found"}), 404


# -----------------------------------------------
# Run Server
# -----------------------------------------------
if __name__ == '__main__':
    app.run(debug=True)