"""📚 奇幻書店的挑戰關卡。"""

from sql_sage.challenges.registry import Challenge, Difficulty

BOOKSTORE_CHALLENGES = [
    Challenge(
        id="bs-01",
        title="初探書架",
        description="列出書店裡所有書籍的書名和價格。",
        dataset="bookstore",
        difficulty=Difficulty.BEGINNER,
        hints=[
            "使用 SELECT 語句從 books 表中查詢",
            "你需要選取 title 和 price 兩個欄位",
            "完整語法：SELECT title, price FROM books",
        ],
        expected_sql="SELECT title, price FROM books",
        tags=["SELECT", "基礎"],
        concepts=["SELECT 基本語法", "選取特定欄位"],
    ),
    Challenge(
        id="bs-02",
        title="科幻迷的最愛",
        description="找出所有科幻類型（genre 為 '科幻'）的書籍名稱和出版年份。",
        dataset="bookstore",
        difficulty=Difficulty.BEGINNER,
        hints=[
            "在 SELECT 後面加上 WHERE 條件",
            "WHERE genre = '科幻'",
            "SELECT title, publish_year FROM books WHERE genre = '科幻'",
        ],
        expected_sql="SELECT title, publish_year FROM books WHERE genre = '科幻'",
        tags=["SELECT", "WHERE", "基礎"],
        concepts=["WHERE 條件篩選", "字串比較"],
    ),
    Challenge(
        id="bs-03",
        title="書價排行榜",
        description="列出所有書籍，依價格從高到低排序，顯示書名、類型和價格。",
        dataset="bookstore",
        difficulty=Difficulty.EASY,
        hints=[
            "使用 ORDER BY 來排序結果",
            "DESC 代表降冪（從大到小）",
            "SELECT title, genre, price FROM books ORDER BY price DESC",
        ],
        expected_sql="SELECT title, genre, price FROM books ORDER BY price DESC",
        tags=["SELECT", "ORDER BY", "排序"],
        concepts=["ORDER BY 排序", "DESC 降冪排列"],
    ),
    Challenge(
        id="bs-04",
        title="各國作家數",
        description="統計每個國家有幾位作家，顯示國家和作家數量。",
        dataset="bookstore",
        difficulty=Difficulty.EASY,
        hints=[
            "需要用 GROUP BY 將同一國家的作家分組",
            "用 COUNT(*) 計算每組的數量",
            "SELECT country, COUNT(*) AS author_count FROM authors GROUP BY country",
        ],
        expected_sql="SELECT country, COUNT(*) AS author_count FROM authors GROUP BY country",
        tags=["GROUP BY", "COUNT", "聚合"],
        concepts=["GROUP BY 分組", "COUNT 聚合函式"],
    ),
    Challenge(
        id="bs-05",
        title="作家與他的書",
        description="列出每本書的書名以及對應的作者名字（需要連結 books 和 authors 兩張表）。",
        dataset="bookstore",
        difficulty=Difficulty.MEDIUM,
        hints=[
            "需要使用 JOIN 連結兩張表",
            "books.author_id 對應 authors.id",
            "SELECT b.title, a.name FROM books b JOIN authors a ON b.author_id = a.id",
        ],
        expected_sql="SELECT b.title, a.name FROM books b JOIN authors a ON b.author_id = a.id",
        tags=["JOIN", "連結"],
        concepts=["INNER JOIN 內連結", "表別名"],
    ),
    Challenge(
        id="bs-06",
        title="熱門作家排行",
        description="找出被訂購次數最多的前 3 位作者名字及其被訂購的總數量。",
        dataset="bookstore",
        difficulty=Difficulty.MEDIUM,
        hints=[
            "需要 JOIN orders → books → authors",
            "用 SUM(o.quantity) 計算訂購總數",
            "GROUP BY 作者，ORDER BY 總數 DESC，LIMIT 3",
        ],
        expected_sql=(
            "SELECT a.name, SUM(o.quantity) AS total_ordered "
            "FROM orders o "
            "JOIN books b ON o.book_id = b.id "
            "JOIN authors a ON b.author_id = a.id "
            "GROUP BY a.name "
            "ORDER BY total_ordered DESC "
            "LIMIT 3"
        ),
        tags=["JOIN", "GROUP BY", "SUM", "LIMIT", "聚合"],
        concepts=["多表 JOIN", "SUM 聚合", "LIMIT 限制筆數"],
    ),
    Challenge(
        id="bs-07",
        title="沉睡的書架",
        description="找出從未被訂購過的書籍名稱。",
        dataset="bookstore",
        difficulty=Difficulty.HARD,
        hints=[
            "可以用 LEFT JOIN 或 NOT IN / NOT EXISTS",
            "LEFT JOIN orders 後篩選 orders.id IS NULL",
            (
                "SELECT b.title FROM books b "
                "LEFT JOIN orders o ON b.id = o.book_id "
                "WHERE o.id IS NULL"
            ),
        ],
        expected_sql=(
            "SELECT b.title FROM books b "
            "LEFT JOIN orders o ON b.id = o.book_id "
            "WHERE o.id IS NULL"
        ),
        tags=["LEFT JOIN", "NULL", "子查詢"],
        concepts=["LEFT JOIN 左外連結", "IS NULL 空值判斷", "找出不存在的資料"],
    ),
    Challenge(
        id="bs-08",
        title="VIP 書蟲",
        description="找出消費總金額最高的顧客名字和消費金額（需計算 quantity × price）。",
        dataset="bookstore",
        difficulty=Difficulty.HARD,
        hints=[
            "需要 JOIN orders → books，再 JOIN customers",
            "用 SUM(o.quantity * b.price) 計算消費總額",
            "GROUP BY 顧客，ORDER BY 總額 DESC，LIMIT 1",
        ],
        expected_sql=(
            "SELECT c.name, SUM(o.quantity * b.price) AS total_spent "
            "FROM orders o "
            "JOIN books b ON o.book_id = b.id "
            "JOIN customers c ON o.customer_id = c.id "
            "GROUP BY c.name "
            "ORDER BY total_spent DESC "
            "LIMIT 1"
        ),
        tags=["JOIN", "GROUP BY", "SUM", "計算"],
        concepts=["多表連結", "運算式聚合", "排序取最大值"],
    ),
    Challenge(
        id="bs-09",
        title="暢銷類型分析",
        description="統計每種書籍類型的總銷售數量，只顯示銷售數量大於 2 的類型。",
        dataset="bookstore",
        difficulty=Difficulty.MEDIUM,
        hints=[
            "JOIN books 和 orders",
            "GROUP BY genre，SUM(quantity)",
            "用 HAVING 篩選聚合結果",
        ],
        expected_sql=(
            "SELECT b.genre, SUM(o.quantity) AS total_sold "
            "FROM orders o "
            "JOIN books b ON o.book_id = b.id "
            "GROUP BY b.genre "
            "HAVING total_sold > 2 "
            "ORDER BY total_sold DESC"
        ),
        tags=["GROUP BY", "HAVING", "SUM"],
        concepts=["HAVING 篩選聚合結果", "HAVING 與 WHERE 的差異"],
    ),
    Challenge(
        id="bs-10",
        title="書價之上",
        description="找出價格高於所有書籍平均價格的書籍名稱和價格。",
        dataset="bookstore",
        difficulty=Difficulty.HARD,
        hints=[
            "需要用子查詢計算平均價格",
            "SELECT AVG(price) FROM books 可取得平均",
            "在 WHERE 中使用子查詢比較",
        ],
        expected_sql=(
            "SELECT title, price FROM books "
            "WHERE price > (SELECT AVG(price) FROM books) "
            "ORDER BY price DESC"
        ),
        tags=["子查詢", "AVG", "比較"],
        concepts=["子查詢 (Subquery)", "AVG 平均值", "WHERE 中嵌套查詢"],
    ),
]
