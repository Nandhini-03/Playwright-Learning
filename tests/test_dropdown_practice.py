from cProfile import label
from itertools import count

from playwright.sync_api import Page, expect

def test_verify_dropdown(page:Page):
    page.goto("https://bstackdemo.com/")

    expect(page.locator('//*[@class="sort"]')).to_be_visible()

    # Select Lowest to highest option
    # page.locator('//*[@class="sort"]//select').click()
    page.locator('//*[@class="sort"]//select').select_option(label='Lowest to highest')
    page.wait_for_timeout(3000)

    products_xpath = '//*[@class="shelf-container"]//*[@id]'
    total_products = page.locator(products_xpath)
    product_name_list = []
    product_price_list = []
    
    for i in range(1, total_products.count()+1):
        product_name = page.locator('(' + products_xpath + ')[' + str(i) + ']//p').text_content()
        product_name_list.append(product_name)
        print("product name : ", product_name)
        product_price = page.locator('(' + products_xpath + ")[" + str(i) + ']//small/following-sibling::b').text_content()
        product_price_list.append(product_price)
        print("product_price", product_price)

    page.wait_for_timeout(3000)

    # Lowest price product
    print("lowest price product", product_name_list[0])

    # Highest price product
    print("highest price product", product_name_list[-1])
