"""📚 奇幻書店資料集。"""

BOOKSTORE_SCHEMA = """
CREATE TABLE authors (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    country TEXT NOT NULL,
    birth_year INTEGER
);

CREATE TABLE books (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    author_id INTEGER NOT NULL,
    genre TEXT NOT NULL,
    price REAL NOT NULL,
    publish_year INTEGER NOT NULL,
    stock INTEGER NOT NULL DEFAULT 0,
    FOREIGN KEY (author_id) REFERENCES authors(id)
);

CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    city TEXT NOT NULL,
    join_date TEXT NOT NULL
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    book_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL DEFAULT 1,
    order_date TEXT NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(id),
    FOREIGN KEY (book_id) REFERENCES books(id)
);
"""

BOOKSTORE_DATA = """
INSERT INTO authors VALUES (1, '村上春樹', '日本', 1949);
INSERT INTO authors VALUES (2, '乙一', '日本', 1978);
INSERT INTO authors VALUES (3, '劉慈欣', '中國', 1963);
INSERT INTO authors VALUES (4, '金庸', '中國', 1924);
INSERT INTO authors VALUES (5, '吳明益', '台灣', 1971);
INSERT INTO authors VALUES (6, 'J.K. 羅琳', '英國', 1965);
INSERT INTO authors VALUES (7, '乙武洋匡', '日本', 1976);

INSERT INTO books VALUES (1, '挪威的森林', 1, '文學', 320, 1987, 15);
INSERT INTO books VALUES (2, '夏與冬的奏鳴曲', 2, '推理', 280, 2001, 8);
INSERT INTO books VALUES (3, '三體', 3, '科幻', 350, 2008, 22);
INSERT INTO books VALUES (4, '射鵰英雄傳', 4, '武俠', 450, 1957, 30);
INSERT INTO books VALUES (5, '天橋上的魔術師', 5, '文學', 300, 2011, 12);
INSERT INTO books VALUES (6, '哈利波特：神秘的魔法石', 6, '奇幻', 380, 1997, 45);
INSERT INTO books VALUES (7, '黑暗森林', 3, '科幻', 360, 2008, 18);
INSERT INTO books VALUES (8, '神鵰俠侶', 4, '武俠', 420, 1959, 25);
INSERT INTO books VALUES (9, '複眼人', 5, '文學', 310, 2011, 10);
INSERT INTO books VALUES (10, '1Q84', 1, '文學', 580, 2009, 7);
INSERT INTO books VALUES (11, '五體不滿足', 7, '傳記', 260, 1998, 14);
INSERT INTO books VALUES (12, '死神的精確度', 2, '推理', 290, 2005, 6);

INSERT INTO customers VALUES (1, '林小明', 'ming@example.com', '台北', '2024-01-15');
INSERT INTO customers VALUES (2, '陳美麗', 'mei@example.com', '高雄', '2024-02-20');
INSERT INTO customers VALUES (3, '王大華', 'dahua@example.com', '台中', '2024-03-01');
INSERT INTO customers VALUES (4, '張文芳', 'wenfang@example.com', '台北', '2024-01-30');
INSERT INTO customers VALUES (5, '李志偉', 'zhiwei@example.com', '新竹', '2024-04-10');
INSERT INTO customers VALUES (6, '黃雅琪', 'yaqi@example.com', '台南', '2023-12-05');

INSERT INTO orders VALUES (1, 1, 3, 1, '2024-05-01');
INSERT INTO orders VALUES (2, 1, 6, 2, '2024-05-01');
INSERT INTO orders VALUES (3, 2, 4, 1, '2024-05-03');
INSERT INTO orders VALUES (4, 3, 1, 1, '2024-05-05');
INSERT INTO orders VALUES (5, 3, 7, 1, '2024-05-05');
INSERT INTO orders VALUES (6, 4, 10, 1, '2024-05-07');
INSERT INTO orders VALUES (7, 5, 5, 3, '2024-05-10');
INSERT INTO orders VALUES (8, 6, 2, 1, '2024-05-12');
INSERT INTO orders VALUES (9, 2, 8, 1, '2024-05-15');
INSERT INTO orders VALUES (10, 1, 12, 1, '2024-05-18');
INSERT INTO orders VALUES (11, 4, 3, 1, '2024-05-20');
INSERT INTO orders VALUES (12, 3, 11, 2, '2024-05-22');
INSERT INTO orders VALUES (13, 6, 9, 1, '2024-05-25');
INSERT INTO orders VALUES (14, 5, 6, 1, '2024-05-28');
INSERT INTO orders VALUES (15, 2, 1, 1, '2024-06-01');
"""
