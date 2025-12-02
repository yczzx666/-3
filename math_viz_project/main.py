from src.math_viz.analyzer import FunctionAnalyzer
from src.math_viz.plotter import plot_function
import sys

def main():
    """
    项目的主入口函数，负责用户交互和流程控制。
    """
    print("="*40)
    print("XSimple Math Visualizer Tool")
    print("="*40)
    
    # 获取用户输入
    expr_input = input("请输入数学表达式 (例如: sin(x)*x 或 x**2 + 2*x): ")
    
    try:
        # 1. 初始化分析器
        analyzer = FunctionAnalyzer(expr_input)
        
        # 2. 显示计算结果
        print("\n[计算分析结果]")
        print(f"原函数: {analyzer.expr}")
        print(f"一阶导数: {analyzer.get_derivative()}")
        print(f"不定积分: {analyzer.get_indefinite_integral()}")
        print(f"泰勒展开 (x=0, n=4): {analyzer.get_taylor_series()}")
        
        crit_points = analyzer.get_critical_points()
        if crit_points:
            print(f"可能的极值点 (x): {crit_points}")
        else:
            print("未找到解析解极值点或计算过于复杂。")

        # 3. 绘图
        print("\n[正在启动绘图窗口...]")
        plot_function(analyzer)

    except Exception as e:
        print(f"错误: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()