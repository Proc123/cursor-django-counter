import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score, accuracy_score, classification_report
from sklearn.preprocessing import StandardScaler

def generate_classification_data():
    """分類問題用のデータを生成"""
    print("分類問題用データを生成中...")
    
    # 2つのクラスを生成（2次元特徴量）
    np.random.seed(42)
    n_samples = 1000
    
    # クラス0: 中心(0,0)の正規分布
    class0_x = np.random.normal(0, 1, n_samples//2)
    class0_y = np.random.normal(0, 1, n_samples//2)
    class0 = np.column_stack([class0_x, class0_y])
    
    # クラス1: 中心(3,3)の正規分布
    class1_x = np.random.normal(3, 1, n_samples//2)
    class1_y = np.random.normal(3, 1, n_samples//2)
    class1 = np.column_stack([class1_x, class1_y])
    
    # データを結合
    X = np.vstack([class0, class1])
    y = np.hstack([np.zeros(n_samples//2), np.ones(n_samples//2)])
    
    return X, y

def generate_regression_data():
    """回帰問題用のデータを生成"""
    print("回帰問題用データを生成中...")
    
    np.random.seed(42)
    n_samples = 200
    
    # 非線形な関係を持つデータ
    X = np.linspace(-5, 5, n_samples).reshape(-1, 1)
    y_true = 2 * X**2 + 3 * X + 1
    noise = np.random.normal(0, 2, (n_samples, 1))
    y = y_true + noise
    
    return X, y.flatten()

def k_nearest_neighbors(X_train, y_train, X_test, k=3):
    """k近傍法による分類"""
    predictions = []
    
    for test_point in X_test:
        # 各テストポイントと全トレーニングポイントの距離を計算
        distances = np.sqrt(np.sum((X_train - test_point)**2, axis=1))
        
        # 最も近いk個のインデックスを取得
        k_indices = np.argsort(distances)[:k]
        
        # k個の近傍のラベルを取得
        k_nearest_labels = y_train[k_indices]
        
        # 多数決で予測
        prediction = np.bincount(k_nearest_labels.astype(int)).argmax()
        predictions.append(prediction)
    
    return np.array(predictions)

def linear_regression_gradient_descent(X, y, learning_rate=0.01, epochs=1000):
    """勾配降下法による線形回帰"""
    n_samples, n_features = X.shape
    
    # パラメータを初期化
    weights = np.random.randn(n_features)
    bias = 0
    
    # コスト履歴を記録
    cost_history = []
    
    for epoch in range(epochs):
        # 予測
        y_pred = np.dot(X, weights) + bias
        
        # コスト計算（平均二乗誤差）
        cost = np.mean((y_pred - y)**2)
        cost_history.append(cost)
        
        # 勾配計算
        dw = (2/n_samples) * np.dot(X.T, (y_pred - y))
        db = (2/n_samples) * np.sum(y_pred - y)
        
        # パラメータ更新
        weights -= learning_rate * dw
        bias -= learning_rate * db
        
        # 100エポックごとに進捗を表示
        if epoch % 100 == 0:
            print(f"Epoch {epoch}, Cost: {cost:.4f}")
    
    return weights, bias, cost_history

def logistic_regression_gradient_descent(X, y, learning_rate=0.01, epochs=1000):
    """勾配降下法によるロジスティック回帰"""
    n_samples, n_features = X.shape
    
    # パラメータを初期化
    weights = np.random.randn(n_features)
    bias = 0
    
    # コスト履歴を記録
    cost_history = []
    
    for epoch in range(epochs):
        # 予測（シグモイド関数）
        z = np.dot(X, weights) + bias
        y_pred = 1 / (1 + np.exp(-z))
        
        # コスト計算（クロスエントロピー）
        cost = -np.mean(y * np.log(y_pred + 1e-15) + (1 - y) * np.log(1 - y_pred + 1e-15))
        cost_history.append(cost)
        
        # 勾配計算
        dw = (1/n_samples) * np.dot(X.T, (y_pred - y))
        db = (1/n_samples) * np.sum(y_pred - y)
        
        # パラメータ更新
        weights -= learning_rate * dw
        bias -= learning_rate * db
        
        # 100エポックごとに進捗を表示
        if epoch % 100 == 0:
            print(f"Epoch {epoch}, Cost: {cost:.4f}")
    
    return weights, bias, cost_history

def decision_boundary_plot(X, y, model_func, title):
    """決定境界をプロット"""
    # メッシュグリッドを作成
    x_min, x_max = X[:, 0].min() - 1, X[:, 0].max() + 1
    y_min, y_max = X[:, 1].min() - 1, X[:, 1].max() + 1
    xx, yy = np.meshgrid(np.arange(x_min, x_max, 0.1),
                         np.arange(y_min, y_max, 0.1))
    
    # 予測
    Z = model_func(np.c_[xx.ravel(), yy.ravel()])
    Z = Z.reshape(xx.shape)
    
    # プロット
    plt.contourf(xx, yy, Z, alpha=0.3)
    plt.scatter(X[:, 0], X[:, 1], c=y, alpha=0.7, edgecolors='black')
    plt.title(title)
    plt.xlabel('特徴量1')
    plt.ylabel('特徴量2')

def classification_demo():
    """分類問題のデモンストレーション"""
    print("\n" + "=" * 50)
    print("分類問題デモンストレーション")
    print("=" * 50)
    
    # データ生成
    X, y = generate_classification_data()
    
    # データ分割
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print(f"トレーニングデータ: {X_train.shape[0]} サンプル")
    print(f"テストデータ: {X_test.shape[0]} サンプル")
    
    # k近傍法による分類
    print("\n1. k近傍法による分類")
    print("-" * 30)
    
    k_values = [1, 3, 5, 7]
    k_scores = []
    
    for k in k_values:
        y_pred = k_nearest_neighbors(X_train, y_train, X_test, k)
        accuracy = accuracy_score(y_test, y_pred)
        k_scores.append(accuracy)
        print(f"k={k}: 精度 {accuracy:.3f}")
    
    # ロジスティック回帰による分類
    print("\n2. ロジスティック回帰による分類")
    print("-" * 30)
    
    # データを標準化
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # ロジスティック回帰を実行
    weights, bias, cost_history = logistic_regression_gradient_descent(X_train_scaled, y_train)
    
    # 予測
    z = np.dot(X_test_scaled, weights) + bias
    y_pred_logistic = (1 / (1 + np.exp(-z)) > 0.5).astype(int)
    
    accuracy_logistic = accuracy_score(y_test, y_pred_logistic)
    print(f"ロジスティック回帰精度: {accuracy_logistic:.3f}")
    
    # 結果の可視化
    plt.figure(figsize=(15, 5))
    
    # コスト履歴
    plt.subplot(1, 3, 1)
    plt.plot(cost_history)
    plt.title('ロジスティック回帰: コスト履歴')
    plt.xlabel('エポック')
    plt.ylabel('コスト')
    plt.grid(True, alpha=0.3)
    
    # k近傍法の決定境界
    plt.subplot(1, 3, 2)
    best_k = k_values[np.argmax(k_scores)]
    y_pred_best = k_nearest_neighbors(X_train, y_train, X_test, best_k)
    
    def knn_predict(X):
        return k_nearest_neighbors(X_train, y_train, X, best_k)
    
    decision_boundary_plot(X_test, y_pred_best, knn_predict, f'k近傍法 (k={best_k})')
    
    # ロジスティック回帰の決定境界
    plt.subplot(1, 3, 3)
    def logistic_predict(X):
        X_scaled = scaler.transform(X)
        z = np.dot(X_scaled, weights) + bias
        return (1 / (1 + np.exp(-z)) > 0.5).astype(int)
    
    decision_boundary_plot(X_test, y_pred_logistic, logistic_predict, 'ロジスティック回帰')
    
    plt.tight_layout()
    plt.show()
    
    return k_scores, accuracy_logistic

def regression_demo():
    """回帰問題のデモンストレーション"""
    print("\n" + "=" * 50)
    print("回帰問題デモンストレーション")
    print("=" * 50)
    
    # データ生成
    X, y = generate_regression_data()
    
    # データ分割
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print(f"トレーニングデータ: {X_train.shape[0]} サンプル")
    print(f"テストデータ: {X_test.shape[0]} サンプル")
    
    # 線形回帰による予測
    print("\n1. 線形回帰による予測")
    print("-" * 30)
    
    # データを標準化
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # 線形回帰を実行
    weights, bias, cost_history = linear_regression_gradient_descent(X_train_scaled, y_train)
    
    # 予測
    y_pred_linear = np.dot(X_test_scaled, weights) + bias
    
    # 評価指標
    mse_linear = mean_squared_error(y_test, y_pred_linear)
    r2_linear = r2_score(y_test, y_pred_linear)
    
    print(f"平均二乗誤差: {mse_linear:.4f}")
    print(f"決定係数: {r2_linear:.4f}")
    
    # 多項式特徴量による回帰
    print("\n2. 多項式特徴量による回帰")
    print("-" * 30)
    
    # 2次多項式特徴量を作成
    X_train_poly = np.column_stack([X_train_scaled, X_train_scaled**2])
    X_test_poly = np.column_stack([X_test_scaled, X_test_scaled**2])
    
    # 多項式回帰を実行
    weights_poly, bias_poly, cost_history_poly = linear_regression_gradient_descent(X_train_poly, y_train)
    
    # 予測
    y_pred_poly = np.dot(X_test_poly, weights_poly) + bias_poly
    
    # 評価指標
    mse_poly = mean_squared_error(y_test, y_pred_poly)
    r2_poly = r2_score(y_test, y_pred_poly)
    
    print(f"平均二乗誤差: {mse_poly:.4f}")
    print(f"決定係数: {r2_poly:.4f}")
    
    # 結果の可視化
    plt.figure(figsize=(15, 5))
    
    # コスト履歴（線形回帰）
    plt.subplot(1, 3, 1)
    plt.plot(cost_history)
    plt.title('線形回帰: コスト履歴')
    plt.xlabel('エポック')
    plt.ylabel('コスト')
    plt.grid(True, alpha=0.3)
    
    # 線形回帰の結果
    plt.subplot(1, 3, 2)
    plt.scatter(X_test, y_test, alpha=0.7, label='実際の値')
    plt.scatter(X_test, y_pred_linear, alpha=0.7, label='線形回帰予測')
    plt.title(f'線形回帰 (R² = {r2_linear:.3f})')
    plt.xlabel('特徴量')
    plt.ylabel('ターゲット')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # 多項式回帰の結果
    plt.subplot(1, 3, 3)
    plt.scatter(X_test, y_test, alpha=0.7, label='実際の値')
    plt.scatter(X_test, y_pred_poly, alpha=0.7, label='多項式回帰予測')
    plt.title(f'多項式回帰 (R² = {r2_poly:.3f})')
    plt.xlabel('特徴量')
    plt.ylabel('ターゲット')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()
    
    return mse_linear, r2_linear, mse_poly, r2_poly

def clustering_demo():
    """クラスタリングのデモンストレーション"""
    print("\n" + "=" * 50)
    print("クラスタリングデモンストレーション")
    print("=" * 50)
    
    # クラスタリング用のデータを生成
    np.random.seed(42)
    n_samples = 300
    
    # 3つのクラスターを生成
    cluster1 = np.random.normal([0, 0], [1, 1], (n_samples//3, 2))
    cluster2 = np.random.normal([4, 4], [1, 1], (n_samples//3, 2))
    cluster3 = np.random.normal([0, 4], [1, 1], (n_samples//3, 2))
    
    X_clustering = np.vstack([cluster1, cluster2, cluster3])
    
    print(f"クラスタリングデータ: {X_clustering.shape[0]} サンプル")
    
    # k-meansクラスタリング（簡易版）
    def kmeans(X, k, max_iters=100):
        n_samples, n_features = X.shape
        
        # ランダムに重心を初期化
        centroids = X[np.random.choice(n_samples, k, replace=False)]
        
        for _ in range(max_iters):
            # 各サンプルを最も近い重心に割り当て
            distances = np.sqrt(((X - centroids[:, np.newaxis])**2).sum(axis=2))
            labels = np.argmin(distances, axis=0)
            
            # 重心を更新
            new_centroids = np.array([X[labels == i].mean(axis=0) for i in range(k)])
            
            # 収束チェック
            if np.all(centroids == new_centroids):
                break
                
            centroids = new_centroids
        
        return labels, centroids
    
    # k-meansを実行
    labels, centroids = kmeans(X_clustering, k=3)
    
    print(f"クラスタリング完了: {len(np.unique(labels))} クラスター")
    
    # 結果の可視化
    plt.figure(figsize=(10, 8))
    
    # クラスタリング結果
    plt.subplot(2, 2, 1)
    scatter = plt.scatter(X_clustering[:, 0], X_clustering[:, 1], c=labels, cmap='viridis', alpha=0.7)
    plt.scatter(centroids[:, 0], centroids[:, 1], c='red', marker='x', s=200, linewidths=3, label='重心')
    plt.title('k-meansクラスタリング結果')
    plt.xlabel('特徴量1')
    plt.ylabel('特徴量2')
    plt.legend()
    plt.colorbar(scatter)
    
    # エルボー法（最適なkの選択）
    plt.subplot(2, 2, 2)
    k_values = range(1, 11)
    inertias = []
    
    for k in k_values:
        if k == 1:
            inertias.append(0)
        else:
            labels_k, centroids_k = kmeans(X_clustering, k)
            # 各サンプルから重心までの距離の二乗和を計算
            inertia = np.sum([np.sum((X_clustering[labels_k == i] - centroids_k[i])**2) 
                             for i in range(k)])
            inertias.append(inertia)
    
    plt.plot(k_values, inertias, 'bo-')
    plt.title('エルボー法')
    plt.xlabel('クラスター数 (k)')
    plt.ylabel('慣性')
    plt.grid(True, alpha=0.3)
    
    # シルエット分析
    plt.subplot(2, 2, 3)
    from sklearn.metrics import silhouette_score
    
    silhouette_scores = []
    for k in range(2, 11):
        labels_k, _ = kmeans(X_clustering, k)
        score = silhouette_score(X_clustering, labels_k)
        silhouette_scores.append(score)
    
    plt.plot(range(2, 11), silhouette_scores, 'go-')
    plt.title('シルエット分析')
    plt.xlabel('クラスター数 (k)')
    plt.ylabel('シルエットスコア')
    plt.grid(True, alpha=0.3)
    
    # クラスター別の統計
    plt.subplot(2, 2, 4)
    cluster_stats = []
    for i in range(len(np.unique(labels))):
        cluster_data = X_clustering[labels == i]
        cluster_stats.append([len(cluster_data), np.mean(cluster_data[:, 0]), np.mean(cluster_data[:, 1])])
    
    cluster_stats = np.array(cluster_stats)
    plt.bar(range(len(cluster_stats)), cluster_stats[:, 0], color=['red', 'blue', 'green'], alpha=0.7)
    plt.title('クラスター別サンプル数')
    plt.xlabel('クラスター')
    plt.ylabel('サンプル数')
    plt.xticks(range(len(cluster_stats)), [f'クラスター{i+1}' for i in range(len(cluster_stats))])
    
    plt.tight_layout()
    plt.show()
    
    return labels, centroids

def main():
    """メイン関数"""
    print("NumPy 機械学習プログラム")
    print("=" * 50)
    
    try:
        # 分類問題のデモ
        k_scores, logistic_accuracy = classification_demo()
        
        # 回帰問題のデモ
        mse_linear, r2_linear, mse_poly, r2_poly = regression_demo()
        
        # クラスタリングのデモ
        labels, centroids = clustering_demo()
        
        # 結果サマリー
        print("\n" + "=" * 50)
        print("機械学習デモンストレーション完了！")
        print("=" * 50)
        
        print("\n📊 結果サマリー")
        print("-" * 30)
        print(f"🏆 最良のk近傍精度: {max(k_scores):.3f}")
        print(f"📈 ロジスティック回帰精度: {logistic_accuracy:.3f}")
        print(f"📉 線形回帰 R²: {r2_linear:.3f}")
        print(f"📊 多項式回帰 R²: {r2_poly:.3f}")
        print(f"🎯 クラスタリング完了: {len(np.unique(labels))} クラスター")
        
    except ImportError as e:
        print(f"必要なライブラリがインストールされていません: {e}")
        print("以下のコマンドでインストールしてください:")
        print("pip install numpy matplotlib scikit-learn")
    except Exception as e:
        print(f"エラーが発生しました: {e}")

if __name__ == "__main__":
    main()




