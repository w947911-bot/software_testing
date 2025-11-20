class Book:
    def __init__(self, name, stock):
        self.name = name
        self.stock = stock

class User:
    def __init__(self, name, exists=True):
        self.name = name
        self.exists = exists

def borrow_book(user, book):
    if not user.exists:
        raise ValueError("用户不存在")
    if book.stock <= 0:
        raise ValueError("图书库存不足")
    book.stock -= 1
    return True