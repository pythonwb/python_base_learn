from nicegui import ui

# 定义表格的列配置
# 每一个字典代表一列的规则
columns = [
    {
        'name': 'name',          # 列的内部标识名称（用于数据关联，必须唯一）
        'label': 'Name',         # 列头显示的文本标题
        'field': 'name',         # 对应 rows 数据字典中的键名（用于提取该列的数据）
        'required': True,        # 标记该列的数据为必填项（如果数据缺失可能会有提示或验证）
        'align': 'left'          # 该列数据的对齐方式：左对齐（'left'）、居中（'center'）、右对齐（'right'）
    },
    {
        'name': 'age',           # 列的内部标识名称
        'label': 'Age',          # 列头显示的文本标题
        'field': 'age',          # 对应 rows 数据字典中的键名
        'sortable': True         # 开启该列的排序功能（点击列头可以升序/降序排列）
    },
]

# 定义表格的数据行
# 每一个字典代表一行数据，字典的键需要与 columns 中的 'field' 对应
rows = [
    {'name': 'Alice', 'age': 18}, # 正常数据行
    {'name': 'Bob', 'age': 21},   # 正常数据行
    {'name': 'Carol'},            # 缺失 'age' 字段的数据行（因为 name 列设置了 required=True，所以 name 必须有值，但 age 非必填可以为空）
]

# 创建并渲染表格组件
table = ui.table(
    columns=columns,      # 传入列配置
    rows=rows,            # 传入行数据
    row_key='name'        # 指定用于唯一标识每一行的键名（类似于数据库的主键）。
                          # 这里指定 'name'，意味着每行数据的 'name' 值必须是唯一的，
                          # NiceGUI 底层会使用这个键来高效地追踪、选择或更新特定的行。
)

# 新增数据

name = ui.input('Name')
age = ui.input('Age')

ui.button('save',on_click=lambda :add())

def add():
    news_dict = {'name':name.value,'age':age.value}
    rows.append(news_dict)
    table.update_rows(rows)

# 数据网格 AG Grid
# 一个用于创建数据网格的元素，它基于 AG Grid。
#
# 方法 run_grid_method 和 run_row_method 可用于与客户端上的AG Grid实例进行交互。


# 创建一个 AG Grid 表格组件
# ui.aggrid 接收一个字典作为配置选项，该字典遵循 AG Grid 的原生 API 规范
grid = ui.aggrid({
    # defaultColDef: 定义所有列的默认属性
    # {'flex': 1} 表示所有列会自动按比例填充表格的剩余宽度，实现自适应布局
    'defaultColDef': {'flex': 1},

    # columnDefs: 定义表格的列配置
    'columnDefs': [
        {'headerName': 'Name', 'field': 'name'},  # headerName: 列头显示名, field: 对应数据字典的键名
        {'headerName': 'Age', 'field': 'age'},
        {'headerName': 'Parent', 'field': 'parent', 'hide': True},  # hide: True 表示默认隐藏该列
    ],

    # rowData: 定义表格的实际行数据
    'rowData': [
        {'name': 'Alice', 'age': 18, 'parent': 'David'},
        {'name': 'Bob', 'age': 21, 'parent': 'Eve'},
        {'name': 'Carol', 'age': 42, 'parent': 'Frank'},
    ],

    # rowSelection: 行选择模式
    # 'multiple' 允许用户按住 Ctrl/Shift 键进行多行选择；若为 'single' 则只能单选
    'rowSelection': 'multiple',
}).classes('max-h-40')  # 使用 Tailwind CSS 类限制表格最大高度为 40 (10rem)，超出部分会出现滚动条


# 定义更新数据的函数
def update():
    # 直接修改 grid.options 字典中 rowData 的第一行数据的 age 字段，使其加 1
    grid.options['rowData'][0]['age'] += 1

    # 调用 grid.update() 将 Python 端的数据变化同步并刷新到前端 UI 上
    grid.update()


# 创建三个操作按钮
# 1. 更新数据按钮：点击调用上面定义的 update 函数
ui.button('Update', on_click=update)

# 2. 全选按钮：
# run_grid_method 允许你直接调用底层 AG Grid 实例的原生 JavaScript 方法
# 'selectAll' 是 AG Grid 的 API，用于选中所有行
ui.button('Select all', on_click=lambda: grid.run_grid_method('selectAll'))

# 3. 显示隐藏列按钮：
# 调用 AG Grid 的 'setColumnsVisible' 方法
# 参数1: ['parent'] 要操作的列的 field 数组
# 参数2: True 表示将其设置为可见
ui.button('Show parent', on_click=lambda: grid.run_grid_method('setColumnsVisible', ['parent'], True))


# 运行 NiceGUI 应用
ui.run()
