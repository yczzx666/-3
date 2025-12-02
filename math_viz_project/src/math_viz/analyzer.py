import sympy as sp
import numpy as np

class FunctionAnalyzer:
    """
    负责数学函数的解析与计算核心逻辑。
    """
    def __init__(self, expression_str: str):
        """
        初始化分析器。
        :param expression_str: 用户输入的数学表达式字符串 (如 'sin(x)*x')
        """
        self.x = sp.symbols('x')
        try:
            # 将字符串解析为 sympy 表达式
            self.expr = sp.sympify(expression_str)
            self.func = sp.lambdify(self.x, self.expr, modules=['numpy'])
        except Exception as e:
            raise ValueError(f"表达式解析失败: {e}")

    def get_derivative(self):
        """计算一阶导数"""
        return sp.diff(self.expr, self.x)

    def get_indefinite_integral(self):
        """计算不定积分"""
        return sp.integrate(self.expr, self.x)

    def get_taylor_series(self, x0=0, n=4):
        """计算泰勒展开"""
        return self.expr.series(self.x, x0, n).removeO()

    def get_critical_points(self):
        """简化的极值点查找（导数为0的点）"""
        try:
            deriv = self.get_derivative()
            points = sp.solve(deriv, self.x)
            # 过滤掉复数解，仅保留实数
            real_points = [p.evalf() for p in points if p.is_real]
            return real_points
        except:
            return []

    def evaluate_numpy(self, x_vals):
        """用于绘图的数据生成"""
        return self.func(x_vals)