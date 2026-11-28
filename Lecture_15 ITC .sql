-- The case of ITC for investing the data base and creating the tables - 




-- create another table name products with following details product id, name, brand, category, price, stock --
CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL UNIQUE,
    brand TEXT,
    category TEXT NOT NULL,
    price REAL CHECK (price>0)
    stock INTEGER
);

-- create another table name sales--
CREATE TABLE sales (
    sales_id INTEGER PRIMARY KEY,
    product_id INTEGER,
    distributor_id INTEGER,
    sales_date DATE,
    quantity INTEGER,
    amount REAL,
    FOREIGN KEY (product_id) REFERENCES products(product_id),
    FOREIGN KEY (distributor_id) REFERENCES distributors(distributor_id)
);     
