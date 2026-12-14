from playwright.sync_api import sync_playwright

# 实例化对象
p = sync_playwright().start()

# 创建浏览器对象
browser = p.chromium.launch(headless=True, slow_mo=2000)

# 创建网页对象
page = browser.new_page()

# 打开指定网页
page.goto('https://www.baidu.com')

# xpath 元素定位
# 定位百度首页的"设置
text1 = page.locator('//span[@name="tj_settingicon"]').text_content()
print(text1)  # 设置

# 通过文本信息来直接定位

text2 = page.locator(('//div[@id="s-top-left"]/a[text()="新闻"]')).text_content()
print(text2)


# 相似元素的定位(同时定位多个元素):
element_lst = page.query_selector_all('//div[@id="s-top-left"]/a')

print(element_lst)

text_lst = [i.text_content() for i in element_lst]
print(text_lst) # ['新闻', 'hao123', '地图', '贴吧', '视频', '图片', '网盘', '文库']


# 点击相似元素
for e in element_lst:
    e.click()
# 输出每个元素的文本内容


browser.close()
