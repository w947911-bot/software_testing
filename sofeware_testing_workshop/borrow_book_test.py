import pytest
from borrow_book_module import borrow_book, User, Book  # 替换为实际模块名

# 测试用例
def test_borrow_book_normal():
    user = User("张三", exists=True)
    book = Book("Python入门", stock=5)
    assert borrow_book(user, book) is True
    assert book.stock == 4

def test_borrow_book_user_not_exist():
    user = User("李四", exists=False)
    book = Book("Java进阶", stock=3)
    with pytest.raises(ValueError, match="用户不存在"):
        borrow_book(user, book)

def test_borrow_book_book_no_stock():
    user = User("王五", exists=True)
    book = Book("数据分析", stock=0)
    with pytest.raises(ValueError, match="图书库存不足"):
        borrow_book(user, book)

def test_borrow_book_multiple_borrow():
    user = User("赵六", exists=True)
    book = Book("算法导论", stock=2)
    borrow_book(user, book)
    borrow_book(user, book)
    assert book.stock == 0
    with pytest.raises(ValueError, match="图书库存不足"):
        borrow_book(user, book)

def test_borrow_book_different_books():
    user = User("孙七", exists=True)
    book1 = Book("C++ Primer", stock=1)
    book2 = Book("数据库原理", stock=1)
    borrow_book(user, book1)
    borrow_book(user, book2)
    assert book1.stock == 0
    assert book2.stock == 0


def borrow_book(user: User, book: Book):
    # 只校验库存，不校验用户是否存在
    if book.stock <= 0:
        raise ValueError("图书库存不足")
    book.stock -= 1
    return True
