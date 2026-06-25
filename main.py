from scraper import get_html
from parser import extract_information


def main():

    print("=" * 50)
    print("INTELLIGENT AI WEB SCRAPER")
    print("=" * 50)

    url = input("\nEnter Website URL: ")

    query = input(
        "\nWhat information do you want to extract?\n> "
    )

    print("\nDownloading webpage...")

    html = get_html(url)

    print("Analyzing with AI...\n")

    result = extract_information(html, query)

    print("=" * 50)
    print("RESULT")
    print("=" * 50)

    print(result)


if __name__ == "__main__":
    main()