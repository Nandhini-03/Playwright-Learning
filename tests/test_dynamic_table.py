from playwright.sync_api import Page, expect

def test_verify_dynamic_table(page:Page):
    page.goto("https://practice.expandtesting.com/dynamic-table")

    table = page.locator("table.table tbody")
    expect(table).to_be_visible()
    rows = table.locator("tr").all()

    for row in rows:
        name = row.locator("td").nth(0).text_content()
        print("name", name)

        if name == 'Chrome':
            tableHeading = page.locator("table.table thead tr th").all()
            print("tableHeading", tableHeading)
            i = -1
            for head in tableHeading:
                i = i+1
                heading = head.inner_text()
                print("heading", heading)
                if heading == 'CPU':
                    chromeCpu = row.locator("td").nth(i).text_content()
                    print("chromeCpu", chromeCpu)
                    break
            break
        # # Inner if loop can also be written as 
        # if name == 'Chrome':
        #     chromeCpu = row.locator("td:has-text('%')").inner_text()
        #     break

    expect(page.locator("#chrome-cpu")).to_contain_text(name + ' ' + heading + ': ' + chromeCpu)




