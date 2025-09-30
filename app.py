# -*- coding: utf-8 -*-
"""
This module contains the main application logic for the Flask-Estoque project.

It includes the Flask application instance, route definitions, and view functions
for handling user requests. The application manages an inventory of products,
allowing users to view, add, edit, and delete products and categories.
"""

import os
from flask import Flask, render_template, request, url_for, flash, redirect
from werkzeug.exceptions import abort
from database import get_db_connection, close_db_connection

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your secret key'

@app.route('/')
def index():
    """
    Displays the main page with a list of all products.

    This function retrieves all products from the database, along with their
    corresponding category names, and renders the main index page.

    Returns:
        str: The rendered HTML of the index page.
    """
    conn = get_db_connection()
    products = conn.execute(
        'SELECT p.id, p.created, p.name, p.description, p.quantity, p.category_id, c.name as category_name'
        ' FROM products p JOIN categories c ON p.category_id = c.id'
        ' ORDER BY p.created DESC'
    ).fetchall()
    close_db_connection(conn)
    return render_template('index.html', products=products)

def get_product(product_id):
    """
    Retrieves a single product from the database by its ID.

    Args:
        product_id (int): The ID of the product to retrieve.

    Returns:
        dict: A dictionary-like object representing the product, or aborts with a
              404 error if the product is not found.
    """
    conn = get_db_connection()
    product = conn.execute(
        'SELECT p.*, c.name as category_name FROM products p'
        ' JOIN categories c ON p.category_id = c.id WHERE p.id = ?', (product_id,)
    ).fetchone()
    close_db_connection(conn)
    if product is None:
        abort(404)
    return product

def get_all_categories():
    """
    Retrieves all categories from the database.

    Returns:
        list: A list of all categories.
    """
    conn = get_db_connection()
    categories = conn.execute('SELECT * FROM categories ORDER BY name').fetchall()
    close_db_connection(conn)
    return categories

@app.route('/<int:product_id>')
def product(product_id):
    """
    Displays the details of a single product.

    Args:
        product_id (int): The ID of the product to display.

    Returns:
        str: The rendered HTML of the product page.
    """
    product = get_product(product_id)
    return render_template('product.html', product=product)

@app.route('/add_product', methods=('GET', 'POST'))
def add_product():
    """
    Handles the creation of a new product.

    If the request method is POST, it processes the form data to create a new
    product in the database. If the form is invalid, it flashes an error message.
    If the request method is GET, it displays the form for adding a new product.

    Returns:
        str: The rendered HTML of the add product page, or a redirect to the
             index page upon successful product creation.
    """
    categories = get_all_categories()
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        quantity = int(request.form['quantity'])
        category_id = int(request.form['category'])

        if not name:
            flash('Name is required!')
        elif not description:
            flash('Description is required!')
        elif not quantity:
            flash('Quantity is required!')
        elif not category_id:
            flash('Category is required!')
        else:
            conn = get_db_connection()
            conn.execute(
                'INSERT INTO products (name, description, quantity, category_id)'
                ' VALUES (?, ?, ?, ?)', (name, description, quantity, category_id)
            )
            conn.commit()
            close_db_connection(conn)
            return redirect(url_for('index'))
    return render_template('add_product.html', categories=categories)

@app.route('/<int:id>/edit', methods=('GET', 'POST'))
def edit_product(id):
    """
    Handles the editing of an existing product.

    If the request method is POST, it updates the product's information in the
    database. If the form is invalid, it flashes an error message. If the
    request method is GET, it displays the form for editing the product.

    Args:
        id (int): The ID of the product to edit.

    Returns:
        str: The rendered HTML of the edit product page, or a redirect to the
             index page upon successful product update.
    """
    product = get_product(id)
    categories = get_all_categories()

    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        quantity = int(request.form['quantity'])
        category_id = int(request.form['category'])

        if not name:
            flash('Name is required!')
        elif not description:
            flash('Description is required!')
        elif not quantity:
            flash('Quantity is required!')
        elif not category_id:
            flash('Category is required!')
        else:
            conn = get_db_connection()
            conn.execute(
                'UPDATE products SET name = ?, description = ?, quantity = ?, category_id = ?'
                ' WHERE id = ?', (name, description, quantity, category_id, id)
            )
            conn.commit()
            close_db_connection(conn)
            return redirect(url_for('index'))

    return render_template('edit_product.html', product=product, categories=categories)

@app.route('/<int:id>/delete', methods=('POST',))
def delete_product(id):
    """
    Deletes a product from the database.

    Args:
        id (int): The ID of the product to delete.

    Returns:
        A redirect to the index page after deleting the product.
    """
    product = get_product(id)
    conn = get_db_connection()
    conn.execute('DELETE FROM products WHERE id = ?', (id,))
    conn.commit()
    close_db_connection(conn)
    flash('"{}" was successfully deleted!'.format(product['name']))
    return redirect(url_for('index'))

@app.route('/add_category', methods=('GET', 'POST'))
def add_category():
    """
    Handles the creation of a new category.

    If the request method is POST, it adds the new category to the database.
    If the category name is not provided, it flashes an error message. If the
    request method is GET, it displays the form for adding a new category.

    Returns:
        str: The rendered HTML of the add category page, or a redirect to the
             index page upon successful category creation.
    """
    if request.method == 'POST':
        category = request.form['category']
        if not category:
            flash('Category name is required!')
        else:
            conn = get_db_connection()
            conn.execute('INSERT INTO categories (name) VALUES (?)', (category,))
            conn.commit()
            close_db_connection(conn)
            return redirect(url_for('index'))
    return render_template('add_category.html')

@app.errorhandler(404)
def page_not_found(e):
    """
    Handles 404 errors by displaying a custom error page.

    Args:
        e: The error object.

    Returns:
        str: The rendered HTML of the 404 error page.
    """
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True)