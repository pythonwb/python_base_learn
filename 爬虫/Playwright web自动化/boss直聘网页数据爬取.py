from playwright.sync_api import sync_playwright
import time
import pandas as pd



# 初始化浏览器
p = sync_playwright().start()
browser = p.chromium.launch(executable_path=r"C:\Users\USER\AppData\Local\Google\Chrome\Application\chrome.exe",
                            headless=False)
page = browser.new_page()


# 获取网页的jd信息
def get_data(url):
    page.goto(url)
    time.sleep(2)
    job_name_element_lst = page.query_selector_all('//span[@class="job-name"]')
    # print(job_name_element_lst)
    job_name_lst = [i.text_content() for i in job_name_element_lst]
    # print(job_name_lst)

    company_name_el = page.query_selector_all('//h3/a')
    company_name = [i.text_content() for i in company_name_el]

    job_salary_element_lst = page.query_selector_all('//span[@class="salary"]')
    job_salary_lst = [i.text_content() for i in job_salary_element_lst]
    #time.sleep(222)
    return job_name_lst, company_name, job_salary_lst


job_dict = {'岗位名称': [], '公司名称': [], '薪酬区间': []}
for i in range(1, 10):
    url = f"https://www.zhipin.com/web/geek/job?query=%E6%95%B0%E6%8D%AE%E5%88%86%E6%9E%90&city=101280100&page={i}"
    job_name, c_name, job_sal = get_data(url)

    job_dict['岗位名称'].extend(job_name)
    job_dict['公司名称'].extend(c_name)
    job_dict['薪酬区间'].extend(job_sal)

    time.sleep(3)

df = pd.DataFrame(job_dict)
# 将薪酬区间列转换为字符串类型
df['薪酬区间'] = df['薪酬区间'].astype(str)


print(df)
df.to_csv('boss岗位.csv')

# 上面可以看见已经成功了
# 接下来测试使用多线程爬取100页数据

