"""內建資料集模組。"""

from sql_sage.datasets.bookstore import BOOKSTORE_SCHEMA, BOOKSTORE_DATA
from sql_sage.datasets.restaurant import RESTAURANT_SCHEMA, RESTAURANT_DATA

DATASETS = {
    "bookstore": {
        "name": "📚 奇幻書店",
        "description": "一間奇幻書店的資料庫，包含書籍、作者、顧客和訂單",
        "schema": BOOKSTORE_SCHEMA,
        "data": BOOKSTORE_DATA,
    },
    "restaurant": {
        "name": "🍜 深夜食堂",
        "description": "一間深夜食堂的資料庫，包含菜單、食材、訂單和評價",
        "schema": RESTAURANT_SCHEMA,
        "data": RESTAURANT_DATA,
    },
}
