from playwright.sync_api import sync_playwright

# 启动webdrive驱动
p = sync_playwright().start()
# 启动浏览器
browser = p.chromium.launch(headless=False)
# 打开网站
page = browser.new_page()
page.goto('https://www.byhy.net/_files/stock1.html')

# 根据文本内容选这包含'11'的元素
elements = page.get_by_text('11').all()
print(type(elements))  # <class 'list'>

# 如果希望内容是以'11'结尾的内容,可以使用正则表达式
import re

elements = page.get_by_text(re.compile('11$')).all()

# 打印出文本内容
for e in elements:
    print(e.inner_text())


# 其他独有的定位方法参考:https://www.byhy.net/etc/playwright/03/#_1


# 根据 元素 role 定位
# <div class="alert-message" role="alert">
#   您已成功注册，很快您将收到一封确认电子邮件
# </div>
# 根据 role 定位
lc = page.get_by_role('alert')

# 打印元素文本
print(lc.inner_text())

# 根据 元素 placeholder 定位
# <input type="text" placeholder="captcha" />


page.get_by_placeholder('captcha',exact=True).fill('白月黑羽')

# 根据 元素关联的 label 定位
'''
  <input aria-label="Username">
  <label for="password-input">Password:</label>
  <input id="password-input">
'''
page.get_by_label("Username").fill("john")
page.get_by_label("Password").fill("secret")

# 根据 元素的 alt text 定位
'''
<img 
  src="https://doc.qt.io/qtforpython/_images/windows-pushbutton.png" 
  alt="qt-button">
'''
href = page.get_by_alt_text("qt-button").get_attribute('src')
print(href)

# 根据 元素 title 定位
'''
  <a href="https://www.byhy.net" title="byhy首页">白月黑羽教程</a>
'''
page.get_by_title("byhy首页").click()

