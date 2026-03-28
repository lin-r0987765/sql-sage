"""🍜 深夜食堂資料集。"""

RESTAURANT_SCHEMA = """
CREATE TABLE menu_items (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    price INTEGER NOT NULL,
    is_vegetarian INTEGER NOT NULL DEFAULT 0,
    spicy_level INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE ingredients (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    unit TEXT NOT NULL,
    stock_quantity REAL NOT NULL,
    supplier TEXT NOT NULL
);

CREATE TABLE menu_ingredients (
    menu_id INTEGER NOT NULL,
    ingredient_id INTEGER NOT NULL,
    amount REAL NOT NULL,
    PRIMARY KEY (menu_id, ingredient_id),
    FOREIGN KEY (menu_id) REFERENCES menu_items(id),
    FOREIGN KEY (ingredient_id) REFERENCES ingredients(id)
);

CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    nickname TEXT NOT NULL,
    first_visit TEXT NOT NULL,
    visit_count INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    menu_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL DEFAULT 1,
    order_time TEXT NOT NULL,
    rating INTEGER,
    comment TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(id),
    FOREIGN KEY (menu_id) REFERENCES menu_items(id)
);
"""

RESTAURANT_DATA = """
INSERT INTO menu_items VALUES (1, '味噌拉麵', '麵類', 180, 0, 0);
INSERT INTO menu_items VALUES (2, '地獄辣拉麵', '麵類', 200, 0, 3);
INSERT INTO menu_items VALUES (3, '玉子燒', '小菜', 80, 1, 0);
INSERT INTO menu_items VALUES (4, '唐揚雞', '小菜', 120, 0, 0);
INSERT INTO menu_items VALUES (5, '鮭魚茶泡飯', '飯類', 160, 0, 0);
INSERT INTO menu_items VALUES (6, '野菜天婦羅', '小菜', 140, 1, 0);
INSERT INTO menu_items VALUES (7, '咖哩烏龍麵', '麵類', 170, 0, 1);
INSERT INTO menu_items VALUES (8, '抹茶冰淇淋', '甜點', 90, 1, 0);
INSERT INTO menu_items VALUES (9, '炸豬排定食', '飯類', 220, 0, 0);
INSERT INTO menu_items VALUES (10, '麻婆豆腐飯', '飯類', 160, 0, 2);

INSERT INTO ingredients VALUES (1, '拉麵麵條', '份', 100, '麵屋一番');
INSERT INTO ingredients VALUES (2, '味噌', 'g', 5000, '信州味噌坊');
INSERT INTO ingredients VALUES (3, '雞蛋', '顆', 200, '快樂農場');
INSERT INTO ingredients VALUES (4, '雞腿肉', 'g', 8000, '鮮肉舖');
INSERT INTO ingredients VALUES (5, '鮭魚', 'g', 3000, '漁港直送');
INSERT INTO ingredients VALUES (6, '白飯', '碗', 300, '池上米行');
INSERT INTO ingredients VALUES (7, '蔬菜綜合', '份', 150, '有機小農');
INSERT INTO ingredients VALUES (8, '抹茶粉', 'g', 500, '宇治茶園');
INSERT INTO ingredients VALUES (9, '豬排', '片', 80, '鮮肉舖');
INSERT INTO ingredients VALUES (10, '豆腐', '塊', 60, '豆之鄉');

INSERT INTO menu_ingredients VALUES (1, 1, 1);
INSERT INTO menu_ingredients VALUES (1, 2, 30);
INSERT INTO menu_ingredients VALUES (2, 1, 1);
INSERT INTO menu_ingredients VALUES (3, 3, 3);
INSERT INTO menu_ingredients VALUES (4, 4, 200);
INSERT INTO menu_ingredients VALUES (5, 5, 100);
INSERT INTO menu_ingredients VALUES (5, 6, 1);
INSERT INTO menu_ingredients VALUES (6, 7, 2);
INSERT INTO menu_ingredients VALUES (8, 8, 10);
INSERT INTO menu_ingredients VALUES (9, 9, 1);
INSERT INTO menu_ingredients VALUES (9, 6, 1);
INSERT INTO menu_ingredients VALUES (10, 10, 1);
INSERT INTO menu_ingredients VALUES (10, 6, 1);

INSERT INTO customers VALUES (1, '夜貓子阿明', '2024-01-10', 15);
INSERT INTO customers VALUES (2, '加班戰士小美', '2024-02-14', 8);
INSERT INTO customers VALUES (3, '退休老張', '2023-11-20', 30);
INSERT INTO customers VALUES (4, '文青小雯', '2024-03-05', 5);
INSERT INTO customers VALUES (5, '健身達人阿偉', '2024-04-01', 12);

INSERT INTO orders VALUES (1, 1, 1, 1, '2024-05-01 22:30', 5, '完美的味噌湯頭！');
INSERT INTO orders VALUES (2, 1, 3, 2, '2024-05-01 22:30', 4, NULL);
INSERT INTO orders VALUES (3, 2, 9, 1, '2024-05-02 21:15', 5, '炸得酥脆多汁');
INSERT INTO orders VALUES (4, 3, 5, 1, '2024-05-03 23:00', 4, '清淡爽口');
INSERT INTO orders VALUES (5, 3, 8, 1, '2024-05-03 23:30', 5, '抹茶味道很正');
INSERT INTO orders VALUES (6, 4, 6, 1, '2024-05-04 20:00', 3, '炸得稍微油了點');
INSERT INTO orders VALUES (7, 4, 8, 2, '2024-05-04 20:30', 5, '甜而不膩');
INSERT INTO orders VALUES (8, 5, 4, 2, '2024-05-05 21:00', 4, '蛋白質補充完成');
INSERT INTO orders VALUES (9, 5, 10, 1, '2024-05-05 21:00', 4, '夠辣夠味');
INSERT INTO orders VALUES (10, 1, 2, 1, '2024-05-06 23:45', 5, '辣到靈魂出竅但超爽');
INSERT INTO orders VALUES (11, 2, 7, 1, '2024-05-07 22:00', 4, '咖哩香氣十足');
INSERT INTO orders VALUES (12, 3, 1, 1, '2024-05-08 22:30', 5, '百吃不膩');
INSERT INTO orders VALUES (13, 1, 9, 1, '2024-05-09 23:00', 4, NULL);
INSERT INTO orders VALUES (14, 2, 2, 1, '2024-05-10 21:30', 3, '太辣了吃不完');
INSERT INTO orders VALUES (15, 5, 3, 3, '2024-05-11 20:45', 5, '玉子燒是正義');
"""
