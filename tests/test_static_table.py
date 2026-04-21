from playwright.sync_api import Page, expect

def test_validate_static_table(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    table = page.locator("table[name='BookTable'] tbody")
    expect(table).to_be_visible()

    # Count number of rows in table
    rows = table.locator("tr")  # using table instead of page, since xpath can append along with table
    expect(rows).to_have_count(7)

    # Count total number of columns/headers
    columns = rows.locator("th")
    expect(columns).to_have_count(4)

    # Read all data from 2nd row of the table
    # secondRow = table.locator("tr").nth(2)
    # secondRowData = secondRow.locator("td").all_text_contents()
    # print("secondRowData", secondRowData)

    # Above can also written using 'rows'
    secondRow = rows.nth(2).locator("td")
    secondRowData = rows.nth(2).locator("td").all_text_contents()
    print("secondRowData2", secondRowData)

    expect(secondRow).to_have_text(['Learn Java', 'Mukesh', 'Java', '500'])

    for data in secondRowData:
        print("data", data)

    # Collect data of all rows
    allRowData = rows.all()  # Convert locator type to list, which will have list of locators

    for row in allRowData[1:]:  # Starts from 1, since 0 points to table header
        datas = row.all_inner_texts()
        print("datas", datas)

    
    # Print Book names whose author is 'Mukesh'
    for row in allRowData[1:]:
        authorName = row.locator("td").nth(1).text_content()
        print("authorName", authorName)
        if authorName == 'Mukesh':
            bookName = row.locator("td").nth(0).text_content()
            print(f"{authorName} \t {bookName}")

    
    # Sum of all prices
    totalPrice = 0
    for row in allRowData[1:]:
        price = row.locator("td").nth(3).text_content()
        totalPrice = totalPrice + int(price)

    print("totalPrice", totalPrice)
    expect(totalPrice) == 7100
