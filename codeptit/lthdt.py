class Book: 
    def __init__(self , title , author): 
        self.title = title 
        self.author = author 
    def __str__ (self): 
        return f"Title : {self.title}, Author : {self.author}"
books = []
n = int(input())
for i in range(n): 
     print(f"\n {i+1}")
     title = input()
     author = input()
     books.append(Book(title,author))
print("\n")
for book in books : 
     print(book)