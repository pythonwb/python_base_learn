from playwright.sync_api import sync_playwright
import time

input('1....')
# 启动 playwright driver 进程
p = sync_playwright().start()

input('2....')
# 启动浏览器，返回 Browser 类型对象
# browser = p.chromium.launch(headless=False)

# 假如需要使用自己的电脑的浏览器,需要找到浏览器的exe的路径
# 加上 executable_path参数
execut_path = r"C:\Users\USER\AppData\Local\Google\Chrome\Application\chrome.exe"
browser = p.chromium.launch(headless=False, executable_path=execut_path)

# 创建新页面，返回 Page 类型对象
page = browser.new_page()
# 打开指定网页
page.goto("https://www.byhy.net/_files/stock1.html")
page.wait_for_timeout(10000)
print(page.title())  # 打印网页标题栏

# 输入通讯，点击查询。这是定位与操作，是自动化重点，后文详细讲解
page.locator('#kw').fill('通讯')  # 输入通讯
page.locator('#go').click()  # 点击查询

# note 页面等待:们不能在Playwright中使用 time.sleep 进行等待。
# note 因为Playwright底层使用的是异步的python库进行各种事件处理，time.sleep 会破坏异步框架的处理逻辑。
# note 可以使用 Page 对象的 wait_for_timeout 方法达到等待效果，单位是 毫秒
page.wait_for_timeout(10000)
# time.sleep(3)

# 打印所有搜索内容
lcs = page.locator(".result-item").all()
# print(lcs)
for lc in lcs:
    print(lc.inner_text())

input('3....')
# 关闭浏览器
# browser.close()
input('4....')
# 关闭 playwright driver 进程
p.stop()

# 可以使用 with as 会话管理，我们的代码简化，不需要调用 start() 和 stop()

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.byhy.net/_files/stock1.html")
    print(page.title())
    page.locator('#kw').fill('通讯\n')
    page.locator('#go').click()
    # 打印所有搜索内容
    lcs = page.locator(".result-item").all()
    for lc in lcs:
        print(lc.inner_text())
    browser.close()

# 示例3
with sync_playwright() as p:
    # 创建浏览器对象
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto('https://www.baidu.com')
    print(page.title)
    browser.close()
