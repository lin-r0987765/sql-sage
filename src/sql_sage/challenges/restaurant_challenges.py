"""🍜 深夜食堂的挑戰關卡。"""

from sql_sage.challenges.registry import Challenge, Difficulty

RESTAURANT_CHALLENGES = [
    Challenge(
        id="rs-01",
        title="菜單一覽",
        description="列出深夜食堂所有菜色的名稱、類別和價格。",
        dataset="restaurant",
        difficulty=Difficulty.BEGINNER,
        hints=[
            "用 SELECT 從 menu_items 表查詢",
            "選取 name, category, price",
            "SELECT name, category, price FROM menu_items",
        ],
        expected_sql="SELECT name, category, price FROM menu_items",
        tags=["SELECT", "基礎"],
        concepts=["SELECT 基本查詢"],
    ),
    Challenge(
        id="rs-02",
        title="素食友善",
        description="找出所有素食菜色（is_vegetarian = 1）的名稱和價格。",
        dataset="restaurant",
        difficulty=Difficulty.BEGINNER,
        hints=[
            "用 WHERE 篩選 is_vegetarian = 1",
            "布林值在 SQLite 中用 0 和 1 表示",
            "SELECT name, price FROM menu_items WHERE is_vegetarian = 1",
        ],
        expected_sql="SELECT name, price FROM menu_items WHERE is_vegetarian = 1",
        tags=["SELECT", "WHERE", "基礎"],
        concepts=["WHERE 條件", "布林值篩選"],
    ),
    Challenge(
        id="rs-03",
        title="人氣王",
        description="找出被點餐次數最多的菜色名稱和被點的總數量。",
        dataset="restaurant",
        difficulty=Difficulty.MEDIUM,
        hints=[
            "JOIN orders 和 menu_items",
            "GROUP BY 菜色，SUM(quantity)",
            "ORDER BY DESC 取最多的",
        ],
        expected_sql=(
            "SELECT m.name, SUM(o.quantity) AS total_orders "
            "FROM orders o "
            "JOIN menu_items m ON o.menu_id = m.id "
            "GROUP BY m.name "
            "ORDER BY total_orders DESC "
            "LIMIT 1"
        ),
        tags=["JOIN", "GROUP BY", "SUM"],
        concepts=["JOIN 連結", "聚合查詢"],
    ),
    Challenge(
        id="rs-04",
        title="美食評論家",
        description="列出所有有留下評論（comment 不為 NULL）的訂單，顯示顧客暱稱、菜色名稱、評分和評論。",
        dataset="restaurant",
        difficulty=Difficulty.MEDIUM,
        hints=[
            "需要 JOIN orders → customers 和 orders → menu_items",
            "用 WHERE comment IS NOT NULL 篩選",
            "SELECT 四個欄位：nickname, name, rating, comment",
        ],
        expected_sql=(
            "SELECT c.nickname, m.name, o.rating, o.comment "
            "FROM orders o "
            "JOIN customers c ON o.customer_id = c.id "
            "JOIN menu_items m ON o.menu_id = m.id "
            "WHERE o.comment IS NOT NULL"
        ),
        tags=["JOIN", "WHERE", "NULL"],
        concepts=["多表 JOIN", "IS NOT NULL"],
    ),
    Challenge(
        id="rs-05",
        title="忠實老饕",
        description="找出造訪次數超過 10 次的常客暱稱和造訪次數，按次數降序排列。",
        dataset="restaurant",
        difficulty=Difficulty.EASY,
        hints=[
            "直接查 customers 表的 visit_count",
            "WHERE visit_count > 10",
            "ORDER BY visit_count DESC",
        ],
        expected_sql=(
            "SELECT nickname, visit_count FROM customers "
            "WHERE visit_count > 10 "
            "ORDER BY visit_count DESC"
        ),
        tags=["SELECT", "WHERE", "ORDER BY"],
        concepts=["比較運算子", "排序"],
    ),
    Challenge(
        id="rs-06",
        title="各類營收",
        description="計算每個菜色類別（category）的總營收（price × quantity），從高到低排列。",
        dataset="restaurant",
        difficulty=Difficulty.HARD,
        hints=[
            "JOIN orders 和 menu_items",
            "GROUP BY category",
            "SUM(m.price * o.quantity) 計算營收",
        ],
        expected_sql=(
            "SELECT m.category, SUM(m.price * o.quantity) AS revenue "
            "FROM orders o "
            "JOIN menu_items m ON o.menu_id = m.id "
            "GROUP BY m.category "
            "ORDER BY revenue DESC"
        ),
        tags=["JOIN", "GROUP BY", "SUM", "計算"],
        concepts=["分組聚合計算", "ORDER BY 搭配聚合"],
    ),
    Challenge(
        id="rs-07",
        title="五星好評",
        description="找出平均評分達到 5 分的菜色名稱和平均評分。",
        dataset="restaurant",
        difficulty=Difficulty.MEDIUM,
        hints=[
            "JOIN orders 和 menu_items",
            "GROUP BY 菜色，AVG(rating)",
            "HAVING avg_rating = 5",
        ],
        expected_sql=(
            "SELECT m.name, AVG(o.rating) AS avg_rating "
            "FROM orders o "
            "JOIN menu_items m ON o.menu_id = m.id "
            "GROUP BY m.name "
            "HAVING avg_rating = 5"
        ),
        tags=["JOIN", "GROUP BY", "AVG", "HAVING"],
        concepts=["AVG 平均值", "HAVING 條件篩選"],
    ),
    Challenge(
        id="rs-08",
        title="食材偵探",
        description="列出「味噌拉麵」所需的所有食材名稱和用量。",
        dataset="restaurant",
        difficulty=Difficulty.HARD,
        hints=[
            "需要 JOIN menu_items → menu_ingredients → ingredients",
            "WHERE 篩選菜色名稱",
            "三表連結是關鍵",
        ],
        expected_sql=(
            "SELECT i.name, mi.amount, i.unit "
            "FROM menu_ingredients mi "
            "JOIN menu_items m ON mi.menu_id = m.id "
            "JOIN ingredients i ON mi.ingredient_id = i.id "
            "WHERE m.name = '味噌拉麵'"
        ),
        tags=["JOIN", "多表連結"],
        concepts=["三表以上的 JOIN", "關聯表查詢"],
    ),
]
