import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

def generate_sample_data():
    """サンプルデータを生成する"""
    print("サンプルデータを生成中...")
    
    # 1. 売上データ（月別）
    months = np.arange(1, 13)
    sales_base = np.array([1000, 1200, 1100, 1300, 1400, 1500, 1600, 1700, 1800, 1900, 2000, 2100])
    sales_noise = np.random.normal(0, 100, 12)
    monthly_sales = sales_base + sales_noise
    
    # 2. 顧客満足度データ（1-5のスケール）
    customer_satisfaction = np.random.normal(4.2, 0.5, 100)
    customer_satisfaction = np.clip(customer_satisfaction, 1, 5)  # 1-5の範囲に制限
    
    # 3. 在庫データ（商品別）
    products = ['商品A', '商品B', '商品C', '商品D', '商品E']
    inventory_levels = np.random.randint(50, 200, 5)
    reorder_points = np.random.randint(20, 80, 5)
    
    # 4. 時間系列データ（日別）
    dates = [datetime.now() - timedelta(days=x) for x in range(30, 0, -1)]
    daily_visitors = np.random.poisson(150, 30)  # ポアソン分布
    
    return {
        'months': months,
        'monthly_sales': monthly_sales,
        'customer_satisfaction': customer_satisfaction,
        'products': products,
        'inventory_levels': inventory_levels,
        'reorder_points': reorder_points,
        'dates': dates,
        'daily_visitors': daily_visitors
    }

def sales_analysis(data):
    """売上データの分析"""
    print("\n" + "=" * 50)
    print("売上データ分析")
    print("=" * 50)
    
    months = data['months']
    sales = data['monthly_sales']
    
    # 基本統計
    print(f"年間総売上: ¥{np.sum(sales):,.0f}")
    print(f"月平均売上: ¥{np.mean(sales):,.0f}")
    print(f"売上標準偏差: ¥{np.std(sales):,.0f}")
    print(f"最高月売上: ¥{np.max(sales):,.0f} (月{months[np.argmax(sales)]})")
    print(f"最低月売上: ¥{np.min(sales):,.0f} (月{months[np.argmin(sales)]})")
    
    # 成長率計算
    growth_rates = np.diff(sales) / sales[:-1] * 100
    print(f"平均月次成長率: {np.mean(growth_rates):.1f}%")
    
    # 季節性分析（移動平均）
    moving_avg_3 = np.convolve(sales, np.ones(3)/3, mode='valid')
    print(f"3ヶ月移動平均: {moving_avg_3}")
    
    # 予測（単純な線形トレンド）
    x = months.reshape(-1, 1)
    y = sales
    slope = np.polyfit(months, sales, 1)[0]
    print(f"売上トレンド（月次増加）: ¥{slope:.0f}")
    
    return growth_rates, moving_avg_3, slope

def customer_analysis(data):
    """顧客満足度データの分析"""
    print("\n" + "=" * 50)
    print("顧客満足度分析")
    print("=" * 50)
    
    satisfaction = data['customer_satisfaction']
    
    # 基本統計
    print(f"平均満足度: {np.mean(satisfaction):.2f}/5.0")
    print(f"満足度標準偏差: {np.std(satisfaction):.2f}")
    print(f"中央値: {np.median(satisfaction):.2f}")
    
    # 満足度分布
    satisfaction_levels = ['非常に不満', '不満', '普通', '満足', '非常に満足']
    satisfaction_counts = np.bincount(np.floor(satisfaction).astype(int))[1:6]
    
    print("\n満足度分布:")
    for level, count in zip(satisfaction_levels, satisfaction_counts):
        percentage = count / len(satisfaction) * 100
        print(f"  {level}: {count}人 ({percentage:.1f}%)")
    
    # 満足度の信頼区間（95%）
    confidence_interval = 1.96 * np.std(satisfaction) / np.sqrt(len(satisfaction))
    print(f"\n95%信頼区間: {np.mean(satisfaction):.2f} ± {confidence_interval:.2f}")
    
    return satisfaction_counts, confidence_interval

def inventory_analysis(data):
    """在庫データの分析"""
    print("\n" + "=" * 50)
    print("在庫データ分析")
    print("=" * 50)
    
    products = data['products']
    inventory = data['inventory_levels']
    reorder_points = data['reorder_points']
    
    # 在庫状況
    print("商品別在庫状況:")
    for i, product in enumerate(products):
        status = "在庫不足" if inventory[i] <= reorder_points[i] else "在庫十分"
        print(f"  {product}: {inventory[i]}個 (発注点: {reorder_points[i]}個) - {status}")
    
    # 総在庫価値（仮定の単価）
    unit_prices = np.array([1000, 1500, 800, 2000, 1200])
    total_inventory_value = np.sum(inventory * unit_prices)
    print(f"\n総在庫価値: ¥{total_inventory_value:,.0f}")
    
    # 在庫回転率（仮定の月間売上）
    monthly_sales_units = np.random.randint(20, 100, 5)
    turnover_rates = monthly_sales_units / inventory
    print(f"\n月間在庫回転率:")
    for i, product in enumerate(products):
        print(f"  {product}: {turnover_rates[i]:.2f}")
    
    return inventory, reorder_points, turnover_rates

def time_series_analysis(data):
    """時系列データの分析"""
    print("\n" + "=" * 50)
    print("時系列データ分析（日次訪問者数）")
    print("=" * 50)
    
    visitors = data['daily_visitors']
    dates = data['dates']
    
    # 基本統計
    print(f"30日間総訪問者数: {np.sum(visitors):,}人")
    print(f"日平均訪問者数: {np.mean(visitors):.1f}人")
    print(f"訪問者数標準偏差: {np.std(visitors):.1f}人")
    
    # トレンド分析
    days = np.arange(1, 31)
    trend_coeff = np.polyfit(days, visitors, 1)
    trend_line = np.polyval(trend_coeff, days)
    
    print(f"訪問者数トレンド: 1日あたり{trend_coeff[0]:.1f}人")
    
    # 週次パターン分析
    weekly_visitors = visitors.reshape(-1, 7)
    weekly_avg = np.mean(weekly_visitors, axis=0)
    weekdays = ['月', '火', '水', '木', '金', '土', '日']
    
    print(f"\n曜日別平均訪問者数:")
    for day, avg in zip(weekdays, weekly_avg):
        print(f"  {day}曜日: {avg:.1f}人")
    
    return visitors, trend_line, weekly_avg

def create_analysis_visualizations(data, analysis_results):
    """分析結果の可視化"""
    print("\n分析結果の可視化を開始...")
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('NumPy データ分析結果', fontsize=16, fontweight='bold')
    
    # 1. 月次売上とトレンド
    ax1 = axes[0, 0]
    months = data['months']
    sales = data['monthly_sales']
    growth_rates, moving_avg, slope = analysis_results['sales']
    
    ax1.plot(months, sales, 'bo-', label='月次売上', linewidth=2, markersize=6)
    ax1.plot(months[2:], moving_avg, 'r--', label='3ヶ月移動平均', linewidth=2)
    ax1.set_title('月次売上推移')
    ax1.set_xlabel('月')
    ax1.set_ylabel('売上 (円)')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # 2. 売上成長率
    ax2 = axes[0, 1]
    ax2.bar(months[1:], growth_rates, color='lightgreen', alpha=0.7)
    ax2.axhline(y=0, color='red', linestyle='--', alpha=0.7)
    ax2.set_title('月次売上成長率')
    ax2.set_xlabel('月')
    ax2.set_ylabel('成長率 (%)')
    ax2.grid(True, alpha=0.3)
    
    # 3. 顧客満足度分布
    ax3 = axes[0, 2]
    satisfaction_counts, _ = analysis_results['customer']
    satisfaction_levels = ['非常に\n不満', '不満', '普通', '満足', '非常に\n満足']
    
    bars = ax3.bar(satisfaction_levels, satisfaction_counts, color='skyblue', alpha=0.7)
    ax3.set_title('顧客満足度分布')
    ax3.set_ylabel('人数')
    ax3.grid(True, alpha=0.3)
    
    # バーの上に数値を表示
    for bar, count in zip(bars, satisfaction_counts):
        height = bar.get_height()
        ax3.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                f'{count}', ha='center', va='bottom')
    
    # 4. 在庫状況
    ax4 = axes[1, 0]
    products = data['products']
    inventory, reorder_points, _ = analysis_results['inventory']
    
    x = np.arange(len(products))
    width = 0.35
    
    ax4.bar(x - width/2, inventory, width, label='現在在庫', color='lightblue', alpha=0.7)
    ax4.bar(x + width/2, reorder_points, width, label='発注点', color='orange', alpha=0.7)
    
    ax4.set_title('商品別在庫状況')
    ax4.set_xlabel('商品')
    ax4.set_ylabel('数量')
    ax4.set_xticks(x)
    ax4.set_xticklabels(products, rotation=45)
    ax4.legend()
    ax4.grid(True, alpha=0.3)
    
    # 5. 日次訪問者数とトレンド
    ax5 = axes[1, 1]
    visitors, trend_line, _ = analysis_results['time_series']
    days = np.arange(1, 31)
    
    ax5.plot(days, visitors, 'go-', label='日次訪問者数', alpha=0.7, markersize=4)
    ax5.plot(days, trend_line, 'r--', label='トレンド線', linewidth=2)
    ax5.set_title('日次訪問者数推移')
    ax5.set_xlabel('日')
    ax5.set_ylabel('訪問者数')
    ax5.legend()
    ax5.grid(True, alpha=0.3)
    
    # 6. 曜日別訪問者数
    ax6 = axes[1, 2]
    weekly_avg = analysis_results['time_series'][2]
    weekdays = ['月', '火', '水', '木', '金', '土', '日']
    
    colors = ['lightcoral', 'lightblue', 'lightgreen', 'lightyellow', 'lightpink', 'lightgray', 'lightcyan']
    bars = ax6.bar(weekdays, weekly_avg, color=colors, alpha=0.7)
    ax6.set_title('曜日別平均訪問者数')
    ax6.set_ylabel('訪問者数')
    ax6.grid(True, alpha=0.3)
    
    # バーの上に数値を表示
    for bar, avg in zip(bars, weekly_avg):
        height = bar.get_height()
        ax6.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                f'{avg:.1f}', ha='center', va='bottom')
    
    plt.tight_layout()
    plt.show()

def main():
    """メイン関数"""
    print("NumPy データ分析プログラム")
    print("=" * 50)
    
    try:
        # サンプルデータ生成
        data = generate_sample_data()
        
        # 各種分析実行
        sales_results = sales_analysis(data)
        customer_results = customer_analysis(data)
        inventory_results = inventory_analysis(data)
        time_series_results = time_series_analysis(data)
        
        # 分析結果をまとめる
        analysis_results = {
            'sales': sales_results,
            'customer': customer_results,
            'inventory': inventory_results,
            'time_series': time_series_results
        }
        
        # 可視化
        create_analysis_visualizations(data, analysis_results)
        
        print("\n" + "=" * 50)
        print("データ分析完了！")
        print("=" * 50)
        
        # 要約レポート
        print("\n📊 分析要約レポート")
        print("-" * 30)
        print(f"📈 売上トレンド: {'上昇' if sales_results[2] > 0 else '下降'}")
        print(f"😊 顧客満足度: {np.mean(data['customer_satisfaction']):.1f}/5.0")
        print(f"📦 在庫不足商品: {np.sum(data['inventory_levels'] <= data['reorder_points'])}件")
        print(f"👥 平均日次訪問者: {np.mean(data['daily_visitors']):.0f}人")
        
    except ImportError as e:
        print(f"必要なライブラリがインストールされていません: {e}")
        print("以下のコマンドでインストールしてください:")
        print("pip install numpy matplotlib")
    except Exception as e:
        print(f"エラーが発生しました: {e}")

if __name__ == "__main__":
    main()




