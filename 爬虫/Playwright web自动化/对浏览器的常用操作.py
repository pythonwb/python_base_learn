from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,
                                args=['--start-maximized'],  # --start-maximized:浏览器窗口最大化,
                                slow_mo=3000)  # slow_mo 每次执行后等待多少毫秒,此处为3秒
    page = browser.new_page(no_viewport=True)
    page.goto('https://www.zhihu.com')
    # page.wait_for_timeout(10000) 等待
    # 点击操作
    page.get_by_text('开通机构号').click()  # click():单机,dbclick():双击
    # 后退
    page.go_back()
    # 前进
    page.go_forward()
    # 刷新网页
    page.reload()
    browser.close() # 关闭浏览器进程
