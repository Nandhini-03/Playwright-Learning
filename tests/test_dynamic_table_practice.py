from playwright.sync_api import Page, expect

def test_verify_dynamic_table_practice(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    table = page.locator("#taskTable tbody")
    expect(table).to_be_visible()

    rows = table.locator("tr")

    tableHeading = page.locator("#taskTable thead tr th").all()

    chromeCpu = ''
    memorySize = ''
    networkSpeed = ''
    diskSpace = ''

    for row in rows.all():
        name = row.locator("td").nth(0).text_content()
        print("name", name)
        
        if name == 'Chrome':
            i = -1
            for head in tableHeading:
                i = i+1
                heading = head.inner_text()
                print("heading", heading)
                if heading == 'CPU (%)':
                    chromeCpu = row.locator("td").nth(i).text_content()
                    print("chromeCpu", chromeCpu)

                if heading == 'Network (Mbps)':
                    networkSpeed = row.locator("td").nth(i).text_content()
                    print("networkSpeed", networkSpeed)
                    

        if name == 'Firefox':
            i = -1
            for head in tableHeading:
                i = i+1
                heading = head.inner_text()
                print("heading", heading)
                if heading == 'Memory (MB)':
                    memorySize = row.locator("td").nth(i).text_content()
                    print("memorySize", memorySize)

                if heading == 'Disk (MB/s)':
                    diskSpace = row.locator("td").nth(i).text_content()
                    print("diskSpace", diskSpace)
                    

    # expect(page.locator("#displayValues [class='chrome-cpu']")).to_have_text(chromeCpu)
    # expect(page.locator("#displayValues [class='firefox-memory']")).to_have_text(memorySize)
    # expect(page.locator("#displayValues [class='chrome-network']")).to_have_text(networkSpeed)
    # expect(page.locator("#displayValues [class='firefox-disk']")).to_have_text(diskSpace)
