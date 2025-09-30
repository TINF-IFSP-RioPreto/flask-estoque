# Flask Estoque

A simple inventory management application built with Flask.

## Description

Flask-Estoque is a web application that allows users to manage a product inventory. Users can add, view, edit, and delete products. Products can be organized into categories.

This project was created to demonstrate a simple CRUD (Create, Read, Update, Delete) application using Flask and SQLite.

## Features

*   List all products
*   Add new products
*   Edit existing products
*   Delete products
*   Add new categories
*   Organize products by category

## Project Structure

```
.
├── app.py              # Main Flask application file
├── database.py         # Database connection and initialization
├── static/
│   ├── schema.sql      # Database schema
│   └── style.css       # CSS styles
├── templates/
│   ├── base.html       # Base HTML template
│   ├── index.html      # Products list page
│   ├── add_product.html # Form to add a new product
│   ├── edit_product.html# Form to edit a product
│   ├── add_category.html# Form to add a new category
│   └── 404.html        # 404 error page
└── README.md
```

## Setup

### Prerequisites

*   Python 3
*   Flask

### Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/your-username/flask-estoque.git
    cd flask-estoque
    ```

2.  **Create a virtual environment and activate it:**

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the dependencies:**

    ```bash
    pip install Flask
    ```

4.  **Initialize the database:**

    The database schema is defined in `static/schema.sql`. To initialize the database, run the following command in a Python shell:

    ```python
    from database import init_db
    init_db()
    ```

    This will create a `database.db` file in the root directory.

## Usage

To run the application, execute the following command:

```bash
python app.py
```

The application will be available at `http://127.0.0.1:5000`.

## Contributing

Contributions are welcome! Please feel free to submit a pull request.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.