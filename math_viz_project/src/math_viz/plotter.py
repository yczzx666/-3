import matplotlib.pyplot as plt
import numpy as np

def plot_function(analyzer, x_range=(-10, 10)):
    """
    绘制原函数及其导数图像
    
    :param analyzer: FunctionAnalyzer 实例
    :param x_range: x轴范围 tuple
    """
    x = np.linspace(x_range[0], x_range[1], 400)
    
    try:
        y = analyzer.evaluate_numpy(x)
        
        plt.figure(figsize=(10, 6))
        
        # 绘制主函数
        plt.plot(x, y, label=f'f(x) = {analyzer.expr}', linewidth=2)
        
        # 设置图表样式
        plt.title("Function Visualization")
        plt.xlabel("x")
        plt.ylabel("y")
        plt.axhline(0, color='black', linewidth=0.5)
        plt.axvline(0, color='black', linewidth=0.5)
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.legend()
        
        print("正在生成图像...")
        plt.show()
        
    except Exception as e:
        print(f"绘图时发生错误: {e}")