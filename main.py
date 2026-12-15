import requests
import csv
from collections import Counter



#this program asks a user to input a year and prints out books that were published that year by Tolkien

API_URL = "https://openlibrary.org/search.json?author=tolkien"  # Replace with your chosen API endpoint


#get raw data
def fetch_data():
   """Fetch data from the API. Returns the raw JSON response, or an empty list on failure."""
   try:
       response = requests.get(API_URL)
       response.raise_for_status()
       return response.json()
   except requests.exceptions.RequestException as e:
       print(f"Error: could not fetch data. {e}")
       return []


#inspect the raw data to understand which fields are available, type of each field and how many values are missing
def inspect_data(records):
    # Get all variable names
    fields = set()

    for record in records:
        fields.update(record.keys())

    # Check each field
    for field in sorted(fields):
        types = Counter()
        missing = 0
        null_values = 0

        for record in records:
            if field not in record:
                missing += 1
            elif record[field] is None:
                null_values += 1
            else:
                types[type(record[field]).__name__] += 1

        #Print out a report
        print(f"\nField: {field}")
        print(f"Data types: {dict(types)}")
        print(f"Missing fields: {missing}") #data is missing
        print(f"Null values: {null_values}") #data has None/Null as a value

def process_data(data):
   """Extract and transform the fields you need. Returns a list of dictionaries."""
   cleaned_books = []

   for book in data:
       title = book.get("title") or "N/A"
       first_publish_year = book.get("first_publish_year") or "N/A"

       if title == "N/A" or first_publish_year == "N/A":
           continue

       cleaned_book = {
           "title": title,
           "first_publish_year": first_publish_year
       }
       cleaned_books.append(cleaned_book)
   return cleaned_books


def export_to_csv(cleaned, filename):
    """Export a list of dicts to a CSV file."""
   
    if not cleaned:
        print("No records to export.")
        return

    fieldnames = set()

    for observation in cleaned:
        fieldnames.update(observation.keys())

    fieldnames = sorted(fieldnames)

    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(cleaned)

    print(f"Exported {len(cleaned)} records to {filename}.")

raw_data = fetch_data()
data = raw_data["docs"]
inspected = inspect_data(data)
cleaned = process_data(inspected)
export_to_csv(cleaned, "tolkien_data.csv")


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


