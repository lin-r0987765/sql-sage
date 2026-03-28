"""資料集完整性測試。"""

import pytest
from sql_sage.engine import SQLEngine
from sql_sage.datasets import DATASETS


@pytest.mark.parametrize("dataset_key", DATASETS.keys())
class TestDatasetIntegrity:
    def test_schema_loads(self, dataset_key):
        """測試 schema 能正確載入。"""
        engine = SQLEngine()
        ds = DATASETS[dataset_key]
        engine.execute_script(ds["schema"])
        engine.close()

    def test_data_loads(self, dataset_key):
        """測試資料能正確載入。"""
        engine = SQLEngine()
        ds = DATASETS[dataset_key]
        engine.execute_script(ds["schema"])
        engine.execute_script(ds["data"])
        engine.close()

    def test_has_tables(self, dataset_key):
        """測試資料集有實際的表和資料。"""
        engine = SQLEngine()
        ds = DATASETS[dataset_key]
        engine.execute_script(ds["schema"])
        engine.execute_script(ds["data"])
        result = engine.execute(
            "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
        )
        assert result.success
        assert result.row_count > 0
        engine.close()


class TestBookstoreData:
    def setup_method(self):
        self.engine = SQLEngine()
        ds = DATASETS["bookstore"]
        self.engine.execute_script(ds["schema"])
        self.engine.execute_script(ds["data"])

    def teardown_method(self):
        self.engine.close()

    def test_authors_count(self):
        r = self.engine.execute("SELECT COUNT(*) FROM authors")
        assert r.rows[0][0] == 7

    def test_books_count(self):
        r = self.engine.execute("SELECT COUNT(*) FROM books")
        assert r.rows[0][0] == 12

    def test_foreign_keys_valid(self):
        r = self.engine.execute(
            "SELECT b.title FROM books b "
            "LEFT JOIN authors a ON b.author_id = a.id "
            "WHERE a.id IS NULL"
        )
        assert r.row_count == 0  # 所有書都有對應作者


class TestRestaurantData:
    def setup_method(self):
        self.engine = SQLEngine()
        ds = DATASETS["restaurant"]
        self.engine.execute_script(ds["schema"])
        self.engine.execute_script(ds["data"])

    def teardown_method(self):
        self.engine.close()

    def test_menu_items_count(self):
        r = self.engine.execute("SELECT COUNT(*) FROM menu_items")
        assert r.rows[0][0] == 10

    def test_customers_count(self):
        r = self.engine.execute("SELECT COUNT(*) FROM customers")
        assert r.rows[0][0] == 5
