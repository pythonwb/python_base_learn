from sklearn.feature_extraction import DictVectorizer
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
import jieba




def dict_demo():
    """
    字典特征提取
    :return:
    """
    data = [{'city': '北京', 'temperature': 100}, {'city': '上海', 'temperature': 60}, {'city': '深圳', 'temperature': 30}]
    # 1.实例化一个转换器类
    # transfer = DictVectorizer(sparse=False)
    transfer = DictVectorizer(sparse=True)
    # 2.调用fit_transform
    data_new = transfer.fit_transform(data)
    print("返回的结果:\n", data_new)
    print("特征名字:\n", transfer.get_feature_names_out())

    return None

def english_demo():
    """
    英文文本特征提取
    :return:
    """
    data = ["I am a boy",
            "I am a girl",
            "I am a student",
            'you are dog']

    data = ["Life is is short",
            "I like python",
            "Life is too long",
            'I like java,java is good']
    # 1.实例化一个转换器类
    transfer = CountVectorizer(stop_words=['hi']) # stop_words参数可以传入停用词,例如上面的案例中,hi是停用词,所以hi不会作为特征,标点符合默认为停留词不做统计
    # 2.调用fit_transform
    data_new = transfer.fit_transform(data)
    print("返回的结果:\n", data_new.toarray()) # 特征的数组和结果的数组位置相对应,数字为多少,表示出现多少次,0表示没有出现,例如上面案例的 'is ,java;都在对应的行出现了2 次,所以对应的数字为2'
    print("特征名字:\n", transfer.get_feature_names_out())

    return None

def cut_words(text):
    """
    中文分词
    :param text:"我爱中国" --> 我 爱 中国
    :return:
    """
    text =" ".join(jieba.cut(text))
    return text

def chinese_demo():
    """
    中文文本特征提取,默认使用空格进行分割,因此先使用jieba进行中文分词
    :return:
    """

    data = ['今天很残酷，明天更残酷，后天会很美好，但绝大多数人都死在明天晚上',
            '我们从何处来？我们是谁？我们向何处去？',
            '人不会踏入同一条河流两次']
    data_lst= [cut_words(text) for text in data]

    # 1.实例化一个转换器类
    transfer = CountVectorizer()
    # 2.调用fit_transform
    data_new = transfer.fit_transform(data_lst)
    print("返回的结果:\n", data_new.toarray()) # 特征的数组和结果的数组位置相对应,数字为多少,表示出现多少次,0表示没有出现,例如上面案例的 'is ,java;都在对应的行出现了2 次,所以对应的数字为2'
    print("特征名字:\n", transfer.get_feature_names_out())

def tfid_demo():
    """
    中文文本特征提取,默认使用空格进行分割,因此先使用jieba进行中文分词
    :return:
    """

    data = ['今天很残酷，明天更残酷，后天会很美好，但绝大多数人都死在明天晚上',
            '我们从何处来？我们是谁？我们向何处去？',
            '人不会踏入同一条河流两次']
    data_lst = [cut_words(text) for text in data]

    # 1.实例化一个转换器类
    transfer = TfidfVectorizer()
    # 2.调用fit_transform
    data_new = transfer.fit_transform(data_lst)
    print("返回的结果:\n",
          data_new.toarray())  # 特征的数组和结果的数组位置相对应,数字为多少,表示出现多少次,0表示没有出现,例如上面案例的 'is ,java;都在对应的行出现了2 次,所以对应的数字为2'
    print("特征名字:\n", transfer.get_feature_names_out())

    return None
if __name__ == '__main__':
    dict_demo()
    english_demo()
    chinese_demo()
    tfid_demo()