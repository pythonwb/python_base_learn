from playwright.sync_api import sync_playwright

url='http://testingedu.com.cn:8000/index.php/Home/USER/login.html'
# 启动 playwright driver 进程
p=sync_playwright().start()
browser = p.chromium.launch(headless=False,slow_mo=2000)
page = browser.new_page()
page.goto(url)
# 登入

# 输入用户名
page.fill('//*[@id="username"]','13800138006') # xpath,输入信息
# 输入密码
page.fill('//*[@id="password"]','123456')

# 输入验证码
page.fill('//*[@id="verify_code"]','111') # 此处为测试界面,可以随意输入

# 点击登入
page.click('//*[@id="loginform"]/div/div[6]/a')

# 图片上传

# 点击个人信息
page.click('//li/a[text()="个人信息"]')

# 点击图片
page.click('//*[@id="preview"]')

# 由于这是一个子窗口,所以需要先定位iframe

# 定位iframe,再调用要操作的元素
page.frame_locator('//*[@id="layui-layer-iframe1"]').locator('//*[@id="filePicker"]/div[2]/input').set_input_files('上传图片.jpg')

# 新增地址
page.goto('http://testingedu.com.cn:8000/index.php/Home/USER/address_list.html')

# 点击增加新地址
page.click('//span[@class="co_blue"]')

# 填写 诸葛亮为收货人
page.fill('//*[@id="address_form"]/div[2]/div/div[2]/div[1]/div/input','张飞')

# 填写固定电话'
page.fill('//*[@id="address_form"]/div[2]/div/div[2]/div[2]/div/input','123456789')

# note 下拉框的选择

# 选择 天津市
# 方法一,采用label文本定位
page.select_option('//*[@id="province"]',label='天津市')
#方法二,采用数字value定位
# 选择吉林省
page.select_option('//*[@id="province"]',value='7531')
# 选择市辖区
page.select_option('//*[@id="city"]','市辖区')
# 选取区县
page.select_option('//*[@id="district"]','河东区')
# 填写详细地址
page.fill('//*[@id="address_form"]/div[2]/div/div[2]/div[4]/div/input','步行街108号')

# 点击保存
page.click('//*[@id="address_submit"]')

# note 根据某一个元素去定位另一个元素
# 删除指定姓名的人的地址
# 删除收件人为'哈哈哈哈哈'的收件地址
page.click()
# 修改地址
browser.close()

