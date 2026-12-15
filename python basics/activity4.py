books = ["matilda", "harry potter", "wonder", "the jungle book", "charlie"]
copies = [4, 0, 6, 3, 2]
library = {book: count for book, count in zip(books, copies)}
print("Library Stock:", library)
available = [book for book in books if library[book] > 0]
print("Available Books:", available)
choice = input("\nWhich book do you want to borrow? ").lower()
if choice not in library or library[choice] == 0:
    print("Sorry, that book is unavailable.")
    exit()
late_fees = [5, 8, 4, 6, 7]
extra_fee = int(input("Enter extra fee to add: "))
updated_fees = list(map(lambda fee: fee + extra_fee, late_fees))
book_fee = updated_fees[books.index(choice)]
library[choice] -= 1

print("\n--- Summary ---")
print("Borrowed:", choice)
print("Late Fee:", book_fee)
print("Remaining Copies:", library[choice])