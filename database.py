# -*- coding: utf-8 -*-
"""
This module provides database functionalities for the Flask-Estoque project.

It includes functions to establish a connection to the SQLite database,
close the connection, and initialize the database with a predefined schema.
The database schema is loaded from an external SQL file.
"""

import sqlite3

def get_db_connection():
    """
    Establishes a connection to the SQLite database.

    The connection is configured to return rows that behave like dictionaries,
    allowing access to columns by name.

    Returns:
        sqlite3.Connection: A connection object to the database.
    """
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

def close_db_connection(conn):
    """
    Closes the specified database connection.

    Args:
        conn (sqlite3.Connection): The connection object to be closed.
    """
    conn.close()

def init_db():
    """
    Initializes the database with the schema defined in 'schema.sql'.

    This function should be called to set up the database for the first time.
    It reads the SQL commands from 'static/schema.sql' and executes them.
    """
    conn = get_db_connection()
    with open('static/schema.sql', 'r') as f:
        conn.executescript(f.read())
    conn.commit()
    close_db_connection(conn)