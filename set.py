

numbers = [1, 2, 3, 4, 4, 5, 5]
s1 = set(numbers)

print("Set:", s1)


s1.add(6)
print("After Add:", s1)


s1.remove(2)
print("After Remove:", s1)


s2 = {4, 5, 6, 7}

print("Union:", s1.union(s2))
print("Intersection:", s1.intersection(s2))
print("Difference:", s1.difference(s2))


#Dictionary

books = {
    "Python Basics": {
        "author": "John",
        "year": 2020,
        "genre": "Programming"
    },
    "Harry Potter": {
        "author": "Rowling",
        "year": 1997,
        "genre": "Fantasy"
    }
}


books["Java Basics"] = {
    "author": "James",
    "year": 2021,
    "genre": "Programming"
}


del books["Harry Potter"]


title = "Python Basics"
if title in books:
    print("Book Found:", books[title])

# Display all books
for name in sorted(books):
    print(name, books[name])
