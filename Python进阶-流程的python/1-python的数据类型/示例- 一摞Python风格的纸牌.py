#  一摞Python风格的纸牌

import collections

# 用collections.namedtuple构建了一个简单的类，表示单张纸牌
Card = collections.namedtuple('Card', ['rank', 'suit'])

"""
# 简单演示Card类的用法
# 创建一个 Card 实例
# 创建一张方块7
beer_card = Card('7', 'diamonds')
print(beer_card)  # Card(rank='7', suit='diamonds')
# 访问字段值
print(beer_card.rank)  # 输出：7
print(beer_card.suit)  # 输出：diamonds
"""

print(len(range(2, 11)))  # 9


class FrenchDeck:
    # 序号,合计13点
    ranks = [str(n) for n in range(2, 11)] + list('JQKA')
    # 花色
    suits = 'spades diamonds clubs hearts'.split()  # 黑桃 方片 梅花 红桃

    def __init__(self):
        # 创建扑克牌
        self._cards = [Card(rank, suit) for suit in self.suits
                       for rank in self.ranks]

    def __len__(self):
        return len(self._cards)

    def __getitem__(self, position):
        return self._cards[position]


# 创建类的实例
deck = FrenchDeck()
print(len(deck))  # 52

# 因为__getitem__方法的存在我们可以遍历整个扑克牌
# for dk in deck:
#     print(dk)

# 抽取第一张,和最后一张,以及前3张

print(deck[0])  # Card(rank='2', suit='spades')
print(deck[-1])  # Card(rank='A', suit='hearts')
print(deck[0:3])  # [Card(rank='2', suit='spades'), Card(rank='3', suit='spades'), Card(rank='4', suit='spades')]
# 随机选择一张
from random import choice

print(choice(deck))  # Card(rank='K', suit='spades')

"""
那么排序呢？按照常规，牌面大小按点数,以及（A最大），以及黑桃（最大）、红心、方块、梅花（最小）的顺序排列。下面按照这个规则定义扑克牌排序函数，梅花2返回0，黑桃A返回51。
"""
suit_values = dict(spades=3, hearts=2, diamonds=1, clubs=0)


def spades_high(card):
    rank_value = FrenchDeck.ranks.index(card.rank)
    return rank_value * len(suit_values) + suit_values[card.suit]


print("排序的扑克")
# 按照牌面大小进行排序
for card in sorted(deck,key=spades_high):
    print(card)
