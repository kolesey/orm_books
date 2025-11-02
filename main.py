import sqlalchemy
import json
from sqlalchemy.orm import sessionmaker
from models import create_tables, Publisher, Book, Shop, Stock, Sale

DSN = 'postgresql://postgres:dtrnjh14@localhost:5432/books'
engine = sqlalchemy.create_engine(DSN)

create_tables(engine)

Session = sessionmaker(bind=engine)
session = Session()

# Заполнение БД
# with open('tests_data.json', 'r') as fd:
#     data = json.load(fd)
#
# model_dict = {
#         'publisher': Publisher,
#         'shop': Shop,
#         'book': Book,
#         'stock': Stock,
#         'sale': Sale,
#     }
#
# for record in data:
#     model = model_dict.get(record.get('model'))
#     session.add(model(id=record.get('pk'), **record.get('fields')))
# session.commit()

publisher = input('Введите имя автора: ')
subq = session.query(Book).join(Book.publisher).filter(Publisher.name == publisher).subquery()

q = session.query(Stock).join(subq, Stock.id_book == subq.c.id)

for stock in q.all():
    result = {}
    q = session.query(Book.title).filter(Book.id == stock.id_book)
    book = q.all()[0][0]
    q = session.query(Shop.name).filter(Shop.id == stock.id_shop)
    shop = q.all()[0][0]
    q = session.query(Sale.price, Sale.date_sale).filter(Sale.id_stock == stock.id)
    for price, date in q.all():
        print(book, shop, price, date, sep=' | ')

session.close()

