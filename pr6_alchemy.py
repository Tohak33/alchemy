from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship

engine = create_engine("sqlite:///library.db", echo=True)
print(engine)

Base = declarative_base()

class Author(Base):
    __tablename__ = 'authors'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    birth_year = Column(Integer)
    
    books = relationship('Book', back_populates='author')

class Book(Base):
    __tablename__ = 'books'
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    year = Column(Integer)
    author_id = Column(Integer, ForeignKey('authors.id'))
    
    author = relationship('Author', back_populates='books')

Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

a1 = Author(name="Михаил Булгаков", birth_year=1891)
a2 = Author(name="Аркадий и Борис Стругацкие", birth_year=1925)
a3 = Author(name="Борис Пастернак", birth_year=1890)

session.add_all([a1, a2, a3])
session.commit()

b1 = Book(title="Мастер и Маргарита", year=1967, author_id=a1.id)
b2 = Book(title="Собачье сердце", year=1925, author_id=a1.id)
b3 = Book(title="Пикник на обочине", year=1972, author_id=a2.id)
b4 = Book(title="Трудно быть богом", year=1964, author_id=a2.id)
b5 = Book(title="Доктор Живаго", year=1957, author_id=a3.id)

session.add_all([b1, b2, b3, b4, b5])
session.commit()

print("\n--- Имена всех авторов ---")
authors = session.query(Author).all()
for author in authors:
    print(author.name)

print("\n--- Изменение имени автора ---")
author_to_update = session.query(Author).filter(Author.name == "Михаил Булгаков").first()
if author_to_update:
    author_to_update.name = "М. А. Булгаков"
    session.commit()
    print(f"Имя успешно изменено на: {author_to_update.name}")

print("\n--- Удаление книги ---")
book_to_delete = session.query(Book).filter(Book.title == "Собачье сердце").first()
if book_to_delete:
    session.delete(book_to_delete)
    session.commit()
    print("Книга 'Собачье сердце' удалена.")

print("\n--- Книги по году (убывание) ---")
books_desc = session.query(Book).order_by(Book.year.desc()).all()
for book in books_desc:
    print(f"{book.title} ({book.year})")

print("\n--- Книги после 1950 года ---")
books_after_1950 = session.query(Book).filter(Book.year > 1950).all()
for book in books_after_1950:
    print(f"{book.title} ({book.year})")

print("\n--- Поиск автора ---")
specific_author = session.query(Author).filter_by(name="Аркадий и Борис Стругацкие").first()
if specific_author:
    print(f"Найден: {specific_author.name}, Год рождения: {specific_author.birth_year}")

print("\n--- Общее количество книг ---")
book_count = session.query(func.count(Book.id)).scalar()
print(f"Количество книг в базе: {book_count}")

print("\n--- Первые 3 книги по алфавиту ---")
first_3_books = session.query(Book).order_by(Book.title).limit(3).all()
for book in first_3_books:
    print(book.title)
