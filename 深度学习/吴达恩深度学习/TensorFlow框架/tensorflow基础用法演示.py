import tensorflow as tf

def tensorflow_add():
    # 原生Python加法
    a = 3
    b = 4
    c = a + b
    print("原生Python加法结果:", c)  # 输出：7

    # TensorFlow加法
    # 创建一个张量,数据类型为float
    a_tensor = tf.constant(3,dtype=tf.float32)
    print(a_tensor)  # 输出：<tf.Tensor: id=0, shape=(), dtype=float32, numpy=3.0>
    print(a_tensor.numpy())  # 输出：3.0
    print(a_tensor.dtype)  # 输出：float32
    # 创建另一个张量,数据类型需要保持一致
    b_tensor = tf.constant(4,dtype=tf.float32)
    c_tensor = a_tensor + b_tensor  # 或 tf.add(a_tensor, b_tensor)[3](@ref)

    # 直接获取结果（无需Session）
    print("TensorFlow加法结果:", c_tensor.numpy())  # 关键修改点

def creat_tensorfor():
    """
    创建一个tensor对象
    :return:
    """
    import numpy as np
    # 将numpy数组转换为tensor
    numpy_array = np.array([1, 2, 3, 4, 5])
    tensor_from_numpy = tf.convert_to_tensor(numpy_array)
    print(tensor_from_numpy)



    # 创建一个全为0的张量
    zeros = tf.zeros([2, 3]) #[2,3]表示2行3列
    print("全为0的张量:\n", zeros.numpy())

    # 创建一个全为1的张量
    ones = tf.ones([2, 3])
    print("全为1的张量:\n", ones.numpy())

    # 创建一个全为某个值的张量
    fill = tf.fill([2, 3], 5)
    print("全为5的张量:\n", fill.numpy())

    # 创建一个随机张量
    random = tf.random.normal([2, 3])
    print("随机张量:\n", random.numpy())



def normal_func1():
    """
    tensorflow的常用函数演示
    :return:
    """
    # 数据类型转换
    x1=tf.constant(3.0,dtype=tf.float32)
    x2=tf.cast(x1,dtype=tf.int32)
    print(x2)  # 输出：<tf.Tensor: id=2, shape=(), dtype=int32, numpy=3>
    # 计算张量维度上元素的最值
    x3=tf.constant([[1,2,3],[4,5,6]],dtype=tf.int32)
    # 最小值
    min_value=tf.reduce_min(x3)
    print(min_value)  # 输出：tf.Tensor(1, shape=(), dtype=int32)
    # 最大值
    max_value=tf.reduce_max(x3)
    print(max_value)  # 输出：tf.Tensor(6, shape=(), dtype=int32)
    # 计算张量维度上元素的平均值
    mean_value=tf.reduce_mean(x3)
    print(mean_value)  # 输出：tf.Tensor(3, shape=(), dtype=int32)

    # 不同轴的操作
    # 不指定维度时默认为全体张量
    min_value =tf.reduce_min(x3)
    print(min_value)  # 输出：tf.Tensor(1, shape=(), dtype=int32
    # 求乘积
    prod_value=tf.reduce_prod(x3)
    print(prod_value)  # 输出：tf.Tensor(720, shape=(), dtype=int32)


    # 沿着指定轴计算张量维度上元素的最值
    min_value_axis=tf.reduce_min(x3,axis=1)

    print(min_value_axis)  # 输出：tf.Tensor([1 4], shape=(2,), dtype=int32)

    # 沿着0轴求平均值
    x4=tf.cast(x3,dtype=tf.float32)
    mean_value_axis_0 = tf.reduce_mean(x4, axis=0)
    print(mean_value_axis_0)  # 输出：tf.Tensor([2.5 3.5 4.5], shape=(3,), dtype=float32)

    # 指定维度求和
    sum_value_axis_1 = tf.reduce_sum(x3, axis=1)
    print(sum_value_axis_1)  # 输出：tf.Tensor([ 6 15], shape=(2,), dtype=int32)
    # 指定维度求乘积
    prod_value_axis_1 = tf.reduce_prod(x3, axis=1)
    print(prod_value_axis_1)  # 输出：tf.Tensor([ 6 120], shape=(2,), dtype=int32)

    prod_value_axis_0 = tf.reduce_prod(x3,axis=0)   #
    print(prod_value_axis_0)  # 输出：tf.Tensor([ 4 10 18], shape=(3,), dtype=int32)


def normal_func2():
    """
    tensorflow的常用函数演示
    :return:
    """
    # tf.Variable() :将变量标记为"可训练",被标记的变量会在反向传播中记录梯度信息,神经网络训练中,常用该函数标记待训练参数
    # tf.Variable(初始值)
    w = tf.Variable(tf.random.normal([2, 3], mean=0, stddev=1))
    print(w)
    """
    <tf.Variable 'Variable:0' shape=(2, 3) dtype=float32, numpy=
    array([[-0.746797  ,  1.4321138 , -0.42194605],
        [-0.3756492 ,  1.674348  ,  0.87150615]], dtype=float32)>
    """
    # 常用数学运算


    """
    对应元素的四则运算:tf.add，tf.subtract,tf.multiply，tf.divid
    平方、次方与开方:tf.square,tf.pow,tf.sqrt
     V矩阵乘:tf.matmul
     note :只有维度相同的才能进行计算 
    """

    """
    常用函数
     tf.data.Dataset.from tensor slices
     √切分传入张量的第一维度，生成输入特征标签对，构建数据集data =tf.data.Dataset.from tensor slices((输入特征,标签))
    """
    features = tf.constant([12, 23, 10, 17])
    labels = tf.constant([1, 0, 1, 0])
    data = tf.data.Dataset.from_tensor_slices((features, labels))
    #print(data)
    for feature, label in data:
        print("feature:", feature.numpy(), "label:", label.numpy())

    """
    常用函数
    tf.GradientTape
    √with结构记录计算过程，gradient求出张量的梯度
    with tf.GradientTape( )as tape:  
    若干个计算过程grad=tape.gradient(函数，对谁求导)
    """
    with tf.GradientTape() as tape:
        w = tf.Variable(tf.constant(3.0))
        loss = tf.pow(w, 2)
    grad = tape.gradient(loss, w)
    print(grad) # tf.Tensor(6.0, shape=(), dtype=float32)





if __name__ == "__main__":
    # tensorflow_add()
    # creat_tensorfor()
    normal_func2()