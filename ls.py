# coding:utf-8
import datetime
import logging
import sys
import random
import time
import threading
from concurrent.futures import ThreadPoolExecutor
from typing import Dict, List, Optional, Tuple

import pandas as pd
from xtquant import xtconstant, xtdata
from xtquant.xttrader import XtQuantTrader
from xtquant.xttype import StockAccount

# ==================== 配置区（请务必修改）====================
ACCOUNT_ID = "92988619"            # 你的资金账号
TRADE_PATH = r'D:\中金财富QMT个人版交易端\userdata_mini'   # MiniQMT 安装目录下的 userdata_mini 路径
# ============================================================

# 日志配置
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('close_loss_control.log', encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


def calculate_macd(close_prices: List[float], fast: int, slow: int, signal: int) -> Tuple[float, float]:
    """计算MACD线和DEA线的最新值"""
    if len(close_prices) < slow:
        return 0.0, 0.0
    series = pd.Series(close_prices)
    ema_fast = series.ewm(span=fast, adjust=False).mean()
    ema_slow = series.ewm(span=slow, adjust=False).mean()
    macd_line = ema_fast - ema_slow
    dea_line = macd_line.ewm(span=signal, adjust=False).mean()
    return macd_line.iloc[-1], dea_line.iloc[-1]


def get_current_prices(stock_list: List[str]) -> Dict[str, Optional[float]]:
    """批量获取多只股票的当前最新价"""
    tick = xtdata.get_full_tick(stock_list)
    result = {}
    for code in stock_list:
        if code in tick and tick[code]['lastPrice'] > 0:
            result[code] = tick[code]['lastPrice']
        else:
            result[code] = None
    return result


def fetch_klines(stock_list: List[str], period: str = '1d') -> Dict[str, List[float]]:
    """批量下载并获取指定周期的收盘价序列"""
    if period == '1w':
        dow_period = '1d'
    else:
        dow_period = period
    for code in stock_list:
        xtdata.download_history_data(code, period=dow_period)

    data = xtdata.get_market_data_ex(
        field_list=["close"],
        stock_list=stock_list,
        period=period,
        count=100,
        dividend_type="none"
    )
    result = {}
    for code in stock_list:
        if code in data and len(data[code]["close"]) >= 26:
            result[code] = data[code]["close"].tolist()
        else:
            result[code] = []
    return result


class CloseLossControlStrategy:
    def __init__(self,
                 macd_fast: int = 12,
                 macd_slow: int = 26,
                 macd_signal: int = 9,
                 sell_ratio_1: float = 0.8,
                 sell_ratio_2: float = 0.5,
                 sell_ratio_3: float = 0.6,
                 support_prices: Dict[str, List[float]] = None):
        self.macd_fast = macd_fast
        self.macd_slow = macd_slow
        self.macd_signal = macd_signal
        self.sell_ratio_1 = sell_ratio_1
        self.sell_ratio_2 = sell_ratio_2
        self.sell_ratio_3 = sell_ratio_3
        self.support_prices = support_prices or {}

        # 记录当天已卖出的股票（跨轮询共享）
        self.sold_today = set()
        self.sold_lock = threading.Lock()

        self.trader, self.account = self._init_trading_env()

    def _init_trading_env(self):
        """初始化交易连接"""
        path = TRADE_PATH
        xtdata.enable_hello = False
        while True:
            try:
                ids = [i for i in range(100, 200)]
                random.shuffle(ids)
                for session_id in ids:
                    logger.info("尝试连接session_id: %d", session_id)
                    acc = StockAccount(ACCOUNT_ID, 'STOCK')
                    xt_trader = XtQuantTrader(path, session_id)
                    xt_trader.start()
                    connect_result = xt_trader.connect()
                    logger.info("连接结果: %d (0表示成功)", connect_result)

                    subscribe_result = xt_trader.subscribe(acc)
                    logger.info("订阅结果: %d (0表示成功)", subscribe_result)

                    if connect_result == 0 and subscribe_result == 0:
                        logger.info("交易连接成功")
                        return xt_trader, acc
                    else:
                        logger.info("连接失败，继续尝试下一个session_id")
                        continue
            except Exception as e:
                logger.error("连接异常，重新尝试: %s", e)

    def is_execution_time(self) -> bool:
        now = datetime.datetime.now()
        start = datetime.time(14, 50)
        end = datetime.time(15, 0)
        return start <= now.time() <= end

    def get_positions(self) -> List:
        positions = self.trader.query_stock_positions(self.account)
        return list(positions) if positions else []

    def decide_sell_by_macd(self, loss_pct: float, macd_day: float, macd_week: float, dea_week: float) -> float:
        if loss_pct > 5.0:
            return self.sell_ratio_1
        if macd_day < 0 and loss_pct > 3.0:
            return self.sell_ratio_2
        if macd_week < 0 and dea_week > 0 and loss_pct > 3.0:
            return self.sell_ratio_3
        return 0.0

    def execute_sell(self, stock_code: str, sell_ratio: float):
        """
        :param stock_code: 股票代码
        :param sell_ratio: 卖出比例 (0-1)
        """
        if sell_ratio <= 0:
            return

        # 查询所有持仓，找到目标股票的最新持仓信息
        positions = self.trader.query_stock_positions(self.account)
        target_pos = None
        for pos in positions:
            if pos.stock_code == stock_code:
                target_pos = pos
                break
        if target_pos is None:
            logger.warning(f"{stock_code} 持仓不存在，无法卖出")
            return

        total_vol = target_pos.m_nVolume
        available_vol = target_pos.m_nCanUseVolume

        if total_vol <= 0 or available_vol <= 0:
            logger.info(f"{stock_code} 无可卖数量（总{total_vol}，可用{available_vol}）")
            return

        # 按比例计算目标卖出股数
        target_vol = int(total_vol * sell_ratio)
        if target_vol <= 0:
            logger.info(f"{stock_code} 按比例{sell_ratio * 100:.1f}%计算股数为0，忽略")
            return

        # 调整为100股的整数倍（仅当目标达到100股）
        if target_vol >= 100:
            sell_vol = (target_vol // 100) * 100
            sell_vol = min(sell_vol, available_vol)
        else:
            logger.info(f"{stock_code} 目标股数 {target_vol} < 100，不执行卖出")
            return

        if sell_vol <= 0:
            logger.info(f"{stock_code} 调整后卖出数量为0，忽略")
            return

        # if stock_code.endswith('.SH'):
        #     # 上交所：对手方最优价格委托
        #     final_price_type = xtconstant.MARKET_PEER_PRICE_FIRST  # 44
        # else:
        #     # 深交所及其他：最优五档即时成交剩余撤销
        #     final_price_type = xtconstant.MARKET_SZ_CONVERT_5_CANCEL  # 47

        # 对手方最优价格委托[上交所[股票]][深交所[股票][期权]][北交所[股票]]
        MARKET_PEER_PRICE_FIRST = 44

        # 执行卖出
        self.trader.order_stock_async(
            account=self.account,
            stock_code=stock_code,
            order_type=xtconstant.STOCK_SELL,
            order_volume=sell_vol,
            price_type=xtconstant.MARKET_PEER_PRICE_FIRST,
            price=-1,
            strategy_name="CloseLossControl",
            order_remark="loss_strategy"
        )
        logger.info(
            f"委托卖出 {stock_code} {sell_vol} 股（比例{sell_ratio * 100:.1f}%，目标{target_vol}股，可用{available_vol}股）")

    def _process_stock(self, pos, total_asset, current_prices, day_klines, week_klines):
        """单只股票的判断逻辑（供线程调用）"""
        code = pos.stock_code
        try:
            # 快速过滤：已卖出则跳过
            with self.sold_lock:
                if code in self.sold_today:
                    logger.info(f"{code} 当天已卖出，跳过")
                    return

            cost_price = pos.avg_price
            total_vol = pos.m_nVolume

            current_price = current_prices.get(code)
            if current_price is None:
                logger.warning(f"{code} 获取最新价失败，跳过")
                return

            stock_value = total_vol * current_price
            stock_ratio = stock_value / total_asset
            logger.info(f"{code} 持仓市值: {stock_value:.2f}, 占总资产比例: {stock_ratio:.2%}")

            if stock_ratio <= 0.1:
                logger.info(f"{code} 持仓占比≤10%，不纳入监控")
                return

            # 支撑位检查
            support_info = self.support_prices.get(code)
            if support_info is not None:
                support_price, support_ratio = support_info[0], support_info[1]
                if current_price < support_price:
                    logger.info(f"{code} 跌破支撑价 {support_price}，触发卖出 {support_ratio*100:.0f}%")
                    self.execute_sell(code, support_ratio)
                    return  # 跌破支撑后不再执行MACD逻辑

            # MACD亏损逻辑
            loss_pct = (cost_price - current_price) / cost_price * 100
            logger.info(f"{code} | 成本:{cost_price:.3f} 现价:{current_price:.3f} 亏损:{loss_pct:.2f}%")

            macd_day, _ = calculate_macd(day_klines.get(code, []),
                                         self.macd_fast, self.macd_slow, self.macd_signal)
            macd_week, dea_week = calculate_macd(week_klines.get(code, []),
                                                  self.macd_fast, self.macd_slow, self.macd_signal)

            sell_ratio = self.decide_sell_by_macd(loss_pct, macd_day, macd_week, dea_week)
            if sell_ratio > 0:
                self.execute_sell(code, sell_ratio)
            else:
                logger.info(f"{code} 未触发卖出条件")
        except Exception as e:
            logger.exception(f"{code} 处理异常: {e}")

    def _execute_check(self):
        """执行一次完整的检查（并发处理）"""
        logger.info("-" * 40)
        logger.info("开始执行单次检查")

        asset = self.trader.query_stock_asset(self.account)
        if not asset:
            logger.error("获取总资产失败")
            return
        total_asset = getattr(asset, 'total_asset', None)
        if not total_asset or total_asset <= 0:
            total_asset = asset.cash + asset.market_value
        if total_asset <= 0:
            logger.error("总资产无效")
            return
        logger.info(f"当前总资产: {total_asset:.2f}")

        positions = self.get_positions()
        if not positions:
            logger.info("当前无可卖持仓")
            return

        stock_list = [p.stock_code for p in positions]
        current_prices = get_current_prices(stock_list)
        day_klines = fetch_klines(stock_list, "1d")
        week_klines = fetch_klines(stock_list, "1w")

        # 使用线程池并发处理
        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = []
            for pos in positions:
                future = executor.submit(self._process_stock, pos, total_asset, current_prices, day_klines, week_klines)
                futures.append(future)
            # 等待所有任务完成
            for future in futures:
                future.result()  # 异常已在内部捕获，不会抛出

        logger.info("单次检查执行完毕")

    def run(self):
        """策略主入口：在收盘前10分钟窗口内每分钟轮询一次"""
        logger.info("=" * 50)
        logger.info("启动收盘风控策略（每分钟轮询）")

        try:
            while self.is_execution_time():
                logger.info(f"当前时间 {datetime.datetime.now().strftime('%H:%M:%S')}，开始检查")
                self._execute_check()
                logger.info("检查完成，休眠60秒")
                time.sleep(60)
        finally:
            # 收盘后清空已卖出记录（可选，程序每天重启通常不需要）
            self.sold_today.clear()
            logger.info("收盘时间已过，策略退出")


if __name__ == "__main__":
    # 示例：支撑价位配置（股票代码 -> [支撑价, 卖出比例]）
    support_dict = {
        "600000.SH": [10.50, 0.5],
        "000001.SZ": [12.30, 0.3],
    }
    strategy = CloseLossControlStrategy(support_prices=support_dict)
    strategy.run()