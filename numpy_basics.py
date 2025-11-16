import numpy as np
import matplotlib.pyplot as plt

def numpy_basics_demo():
    """NumPyの基本的な操作をデモンストレーションする"""
    print("=" * 50)
    print("NumPy 基本操作デモンストレーション")
    print("=" * 50)
    
    # 1. 配列の作成
    print("\n1. 配列の作成")
    print("-" * 30)
    
    # 基本的な配列作成
    arr1 = np.array([1, 2, 3, 4, 5])
    arr2 = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    arr3 = np.zeros((3, 4))
    arr4 = np.ones((2, 3))
    arr5 = np.arange(0, 20, 2)  # 0から20まで2刻み
    arr6 = np.linspace(0, 10, 11)  # 0から10まで11個の等間隔
    
    print(f"1次元配列: {arr1}")
    print(f"2次元配列:\n{arr2}")
    print(f"ゼロ配列:\n{arr3}")
    print(f"1の配列:\n{arr4}")
    print(f"範囲配列: {arr5}")
    print(f"等間隔配列: {arr6}")
    
    # 2. 配列の形状と次元
    print("\n2. 配列の形状と次元")
    print("-" * 30)
    
    print(f"arr1 の形状: {arr1.shape}, 次元: {arr1.ndim}")
    print(f"arr2 の形状: {arr2.shape}, 次元: {arr2.ndim}")
    print(f"arr2 の要素数: {arr2.size}")
    print(f"arr2 のデータ型: {arr2.dtype}")
    
    # 3. 配列の操作
    print("\n3. 配列の操作")
    print("-" * 30)
    
    # 形状変更
    reshaped = arr1.reshape(5, 1)
    print(f"形状変更 (5,1):\n{reshaped}")
    
    # 転置
    transposed = arr2.T
    print(f"転置:\n{transposed}")
    
    # フラット化
    flattened = arr2.flatten()
    print(f"フラット化: {flattened}")
    
    # 4. 数学的演算
    print("\n4. 数学的演算")
    print("-" * 30)
    
    # 基本演算
    print(f"arr1 + 10: {arr1 + 10}")
    print(f"arr1 * 2: {arr1 * 2}")
    print(f"arr1 ** 2: {arr1 ** 2}")
    print(f"np.sqrt(arr1): {np.sqrt(arr1)}")
    
    # 統計関数
    print(f"arr1 の平均: {np.mean(arr1):.2f}")
    print(f"arr1 の標準偏差: {np.std(arr1):.2f}")
    print(f"arr1 の最大値: {np.max(arr1)}")
    print(f"arr1 の最小値: {np.min(arr1)}")
    print(f"arr1 の合計: {np.sum(arr1)}")
    
    # 5. インデックスとスライシング
    print("\n5. インデックスとスライシング")
    print("-" * 30)
    
    print(f"arr1[2]: {arr1[2]}")
    print(f"arr1[1:4]: {arr1[1:4]}")
    print(f"arr1[::2]: {arr1[::2]}")  # 2刻み
    
    print(f"arr2[1, 1]: {arr2[1, 1]}")
    print(f"arr2[0:2, 1:3]:\n{arr2[0:2, 1:3]}")
    
    # 6. 条件付きインデックス
    print("\n6. 条件付きインデックス")
    print("-" * 30)
    
    condition = arr1 > 3
    print(f"arr1 > 3 の条件: {condition}")
    print(f"条件を満たす要素: {arr1[condition]}")
    
    # 7. 配列の結合
    print("\n7. 配列の結合")
    print("-" * 30)
    
    # 水平結合
    h_combined = np.hstack([arr1.reshape(-1, 1), arr1.reshape(-1, 1)])
    print(f"水平結合:\n{h_combined}")
    
    # 垂直結合
    v_combined = np.vstack([arr1, arr1 * 2])
    print(f"垂直結合:\n{v_combined}")
    
    # 8. ランダム配列
    print("\n8. ランダム配列")
    print("-" * 30)
    
    np.random.seed(42)  # 再現性のため
    random_arr = np.random.rand(3, 3)
    print(f"ランダム配列:\n{random_arr}")
    
    normal_arr = np.random.normal(0, 1, (3, 3))
    print(f"正規分布配列:\n{normal_arr}")
    
    return arr1, arr2, random_arr

def numpy_advanced_demo():
    """NumPyの高度な機能をデモンストレーションする"""
    print("\n" + "=" * 50)
    print("NumPy 高度な機能デモンストレーション")
    print("=" * 50)
    
    # 1. ブロードキャスト
    print("\n1. ブロードキャスト")
    print("-" * 30)
    
    arr = np.array([[1, 2, 3], [4, 5, 6]])
    print(f"元の配列:\n{arr}")
    print(f"配列 + スカラー:\n{arr + 10}")
    print(f"配列 * スカラー:\n{arr * 2}")
    
    # 2. ユニバーサル関数
    print("\n2. ユニバーサル関数")
    print("-" * 30)
    
    angles = np.array([0, np.pi/4, np.pi/2, np.pi])
    print(f"角度 (ラジアン): {angles}")
    print(f"sin(角度): {np.sin(angles)}")
    print(f"cos(角度): {np.cos(angles)}")
    print(f"tan(角度): {np.tan(angles)}")
    
    # 3. 線形代数
    print("\n3. 線形代数")
    print("-" * 30)
    
    matrix = np.array([[2, 1], [1, 3]])
    print(f"行列:\n{matrix}")
    print(f"行列式: {np.linalg.det(matrix):.2f}")
    print(f"逆行列:\n{np.linalg.inv(matrix)}")
    
    eigenvalues, eigenvectors = np.linalg.eig(matrix)
    print(f"固有値: {eigenvalues}")
    print(f"固有ベクトル:\n{eigenvectors}")
    
    # 4. 統計関数
    print("\n4. 統計関数")
    print("-" * 30)
    
    data = np.random.normal(100, 15, 1000)  # 平均100, 標準偏差15の1000個のデータ
    print(f"データの形状: {data.shape}")
    print(f"平均: {np.mean(data):.2f}")
    print(f"中央値: {np.median(data):.2f}")
    print(f"標準偏差: {np.std(data):.2f}")
    print(f"分散: {np.var(data):.2f}")
    print(f"25パーセンタイル: {np.percentile(data, 25):.2f}")
    print(f"75パーセンタイル: {np.percentile(data, 75):.2f}")
    
    return data, matrix

def numpy_visualization_demo(data, matrix):
    """NumPyデータの可視化デモンストレーション"""
    print("\n" + "=" * 50)
    print("NumPy データ可視化デモンストレーション")
    print("=" * 50)
    
    # ヒストグラム
    plt.figure(figsize=(15, 10))
    
    plt.subplot(2, 3, 1)
    plt.hist(data, bins=30, alpha=0.7, color='skyblue', edgecolor='black')
    plt.title('データのヒストグラム')
    plt.xlabel('値')
    plt.ylabel('頻度')
    plt.grid(True, alpha=0.3)
    
    # 箱ひげ図
    plt.subplot(2, 3, 2)
    plt.boxplot(data)
    plt.title('箱ひげ図')
    plt.ylabel('値')
    plt.grid(True, alpha=0.3)
    
    # 行列のヒートマップ
    plt.subplot(2, 3, 3)
    plt.imshow(matrix, cmap='viridis', interpolation='nearest')
    plt.colorbar()
    plt.title('行列のヒートマップ')
    plt.xticks([0, 1])
    plt.yticks([0, 1])
    
    # ランダムデータの散布図
    plt.subplot(2, 3, 4)
    x = np.random.rand(100)
    y = np.random.rand(100)
    plt.scatter(x, y, alpha=0.6, color='red')
    plt.title('ランダム散布図')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.grid(True, alpha=0.3)
    
    # 関数のプロット
    plt.subplot(2, 3, 5)
    x = np.linspace(-5, 5, 100)
    y = x**2 + 2*x + 1
    plt.plot(x, y, 'g-', linewidth=2)
    plt.title('二次関数: y = x² + 2x + 1')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.grid(True, alpha=0.3)
    
    # 3Dプロット
    plt.subplot(2, 3, 6)
    x = np.linspace(-3, 3, 50)
    y = np.linspace(-3, 3, 50)
    X, Y = np.meshgrid(x, y)
    Z = np.sin(np.sqrt(X**2 + Y**2))
    
    contour = plt.contour(X, Y, Z, levels=10)
    plt.clabel(contour, inline=True, fontsize=8)
    plt.title('2D等高線図')
    plt.xlabel('x')
    plt.ylabel('y')
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    try:
        # 基本操作のデモ
        arr1, arr2, random_arr = numpy_basics_demo()
        
        # 高度な機能のデモ
        data, matrix = numpy_advanced_demo()
        
        # 可視化のデモ
        print("\n可視化を開始します...")
        numpy_visualization_demo(data, matrix)
        
        print("\n" + "=" * 50)
        print("NumPy デモンストレーション完了！")
        print("=" * 50)
        
    except ImportError as e:
        print(f"必要なライブラリがインストールされていません: {e}")
        print("以下のコマンドでインストールしてください:")
        print("pip install numpy matplotlib")
    except Exception as e:
        print(f"エラーが発生しました: {e}")




