BOOK PRICE WATCH
- Student and project:
- Student: Vohra Aksha yasinbhai
- Enrollment id: 2404350333
- Project type: Python data automation

Purpose and expected result:
BookPrice Watch checks book prices on the educational site books.toscrape.com, saves a dated record to CSV, and alerts the user when a selected book's price falls below a target. The first run establishes the current price; later runs compare new prices with that saved history.

Main features:
- Select a book by its page link or title.
- fetch and parse the current price at a user-configured interval, such as once daily.
- Save date, book title, price, currency, and source URL to CSV.
- Compare the current price with a target and send an alert when it is below the target.
- Report missing books, page errors, and price parsing problems.

Other feathers:
- price history graph in csv
- discount message in percentage
- auto scheduler
- daily stock check

 - BookPriceWatch/
├── book_price_watch.py
├── config.json
├── price_history.csv      <- Auto banega
├── price_history.png      <- Graph auto banega
└── requirements.txt

REFERENCES:

- YouTube - Amazon Price Scraper and Auto Mailer Python App.
    https://www.youtube.com/watch?v=hrrw7NWgFNk

- GitHub - Price-Tracker-Application.
    https://github.com/ReversePython/Price-Tracker-Application

- Website - How to Build a Price Tracker With Python.
    https://oxylabs.io/blog/how-to-build-a-price-tracker-with-python
