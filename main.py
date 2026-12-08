import requests
#this program asks a user to input a year and prints out books that were published that year by Tolkien

API_URL = "https://openlibrary.org/search.json?author=tolkien"  # Replace with your chosen API endpoint


def fetch_data():
   """Fetch data from the API. Returns the raw JSON response, or an empty list on failure."""
   try:
       response = requests.get(API_URL)
       response.raise_for_status()
       return response.json()
   except requests.exceptions.RequestException as e:
       print(f"Error: could not fetch data. {e}")
       return []



def process_data(data):
   """Extract and transform the fields you need. Returns a list of dictionaries."""
   cleaned_books = []

   for book in data:
       cleaned_book = {
           "title": book.get("title", "N/A"),
           "first_publish_year": book.get("first_publish_year", "N/A")
       }
       cleaned_books.append(cleaned_book)
   return cleaned_books



def display_results(results):
    """Print results to the terminal in a readable format."""
    print(f"\n{'Title':<60} {'Publication year':<20}")
    print("-" * 90)
    sorted_by_year = sorted(results, key=lambda c: (
                            c.get("first_publish_year")=="N/A",
                            c.get("first_publish_year") if isinstance(c.get("first_publish_year"),int) else 0), reverse=False)
    for c in sorted_by_year[:10]:
        print(f"{c['title']:<60} {c.get('first_publish_year', 'N/A'):<20}")

def show_menu():
    """
    Displays the menu
    """
    print('''
    === Books by Tolkien ===
    1. Search books by publication year
    2. Search books by title
    3. Quit
 ''')
    option = input("Choose an option (1-3):")
    return option

def main():
    raw = fetch_data()

    if not raw:
        print("Couldn't load the books. Please try again later.")
        return
    else:
        data = raw["docs"]

    records = process_data(data)

    while True:
        option=show_menu()  
        if option == "1":
           search = int(input("Enter a publication year: "))
           try:
            search = int(input("Enter a publication year: "))
            results = [book for book in records if book.get('first_publish_year') == search]
            display_results(results)
           except ValueError:
            print("Invalid choice. Please enter a year.")

        elif option == "2":
            search = input("Enter a title: ").strip().lower()
            results = [book for book in records if search in book.get("title").lower()]
            display_results(results)

            
        elif option == "3":
            print("Program terminated.Thank you and Goodbye!")
            break


if __name__ == "__main__":
    main()


