"""
M5 Matplotlib & Seaborn 視覺化 — 課後作業
==========================================
情境：把分析結果做成圖表，用視覺化說故事。

資料路徑：datasets/ecommerce/orders_enriched.csv
"""
import matplotlib
matplotlib.use("Agg")  # 無 GUI 環境也能跑
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def _load_data():
    """輔助函式：讀取資料"""
    return pd.read_csv("datasets/ecommerce/orders_enriched.csv",
                       parse_dates=["order_date"])


# ============================================================
# 🟢 送分題（每題 10 分，共 30 分）
# ============================================================

def green_bar_category():
    """
    畫出每個商品類別 (category) 的訂單數長條圖
    回傳 matplotlib Figure 物件
    提示：sns.countplot 或 value_counts().plot.bar()
    """
    # TODO: 你的程式碼
    df = _load_data()
    plt.figure(figsize=(8, 5))
    sns.countplot(data=df, x='category')
    return plt.gcf()


def green_hist_amount():
    """
    畫出訂單金額 (amount) 的分佈直方圖，分 20 個 bin
    回傳 matplotlib Figure 物件
    提示：sns.histplot(bins=20) 或 plt.hist()
    """
    # TODO: 你的程式碼
    df = _load_data()
    plt.figure(figsize=(8, 5))
    sns.histplot(data=df, x='amount', bins=20)
    return plt.gcf()


def green_set_labels():
    """
    建立一個簡單的長條圖（內容不限），但必須設定：
    - 圖標題 (title)
    - X 軸標籤 (xlabel)
    - Y 軸標籤 (ylabel)
    回傳 matplotlib Figure 物件
    """
    # TODO: 你的程式碼
    df = _load_data()
    plt.figure(figsize=(8, 5))
    sns.countplot(data=df, x='category')
    plt.title("訂單數 by 商品類別")
    plt.xlabel("商品類別")
    plt.ylabel("訂單數")
    return plt.gcf()


# ============================================================
# 🟡 核心題（每題 15 分，共 45 分）
# ============================================================

def yellow_line_region_trend():
    """
    畫折線圖：比較 North 和 South 兩個地區的月營收趨勢
    - X 軸：月份
    - Y 軸：該月總營收
    - 兩條線，有圖例 (legend)
    回傳 matplotlib Figure 物件
    提示：分別 groupby 再 plot，或用 sns.lineplot(hue='region')
    """
    # TODO: 你的程式碼
    df = _load_data()
    df['month'] = df['order_date'].dt.to_period('M')
    monthly_revenue = df.groupby(['month', 'region'])['amount'].sum().reset_index()
    plt.figure(figsize=(10, 6))
    sns.lineplot(data=monthly_revenue, x='month', y='amount', hue='region', marker='o')
    plt.title("North vs South 月營收趨勢")
    plt.xlabel("月份")
    plt.ylabel("總營收")
    return plt.gcf()


def yellow_box_vip():
    """
    畫箱形圖：比較不同 VIP 等級 (vip_level) 的訂單金額分佈
    回傳 matplotlib Figure 物件
    提示：sns.boxplot(x='vip_level', y='amount', data=df)
    """
    # TODO: 你的程式碼
    df = _load_data()
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x='vip_level', y='amount')
    return plt.gcf()


def yellow_scatter_price_amount():
    """
    畫散佈圖：X=商品單價 (unit_price)，Y=訂單金額 (amount)
    回傳 matplotlib Figure 物件
    提示：plt.scatter() 或 sns.scatterplot()
    """
    # TODO: 你的程式碼
    df = _load_data()
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x='unit_price', y='amount')
    return plt.gcf()


# ============================================================
# 🔴 挑戰題（25 分）
# ============================================================

def red_category_dashboard(category="Electronics"):
    """
    針對指定類別，畫 2×2 的 subplot dashboard：
    1. 左上：該類別月營收趨勢 (折線圖)
    2. 右上：該類別各地區營收 (長條圖)
    3. 左下：該類別 Top 5 商品營收 (水平長條圖)
    4. 右下：該類別訂單金額分佈 (直方圖)

    回傳 matplotlib Figure 物件
    提示：fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    """
    # TODO: 你的程式碼
    df = _load_data()
    category_df = df[df['category'] == category]
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    # 1. 月營收趨勢
    category_df['month'] = category_df['order_date'].dt.to_period('M')
    monthly_revenue = category_df.groupby('month')['amount'].sum().reset_index()
    sns.lineplot(data=monthly_revenue, x='month', y='amount', ax=axes[0, 0], marker='o')
    axes[0, 0].set_title(f"{category} 月營收趨勢")
    axes[0, 0].set_xlabel("月份")
    axes[0, 0].set_ylabel("總營收")
    # 2. 各地區營收
    region_revenue = category_df.groupby('region')['amount'].sum().reset_index()
    sns.barplot(data=region_revenue, x='region', y='amount', ax=axes[0, 1])
    axes[0, 1].set_title(f"{category} 各地區營收")
    axes[0, 1].set_xlabel("地區")
    axes[0, 1].set_ylabel("總營收")
    # 3. Top 5 商品營收
    top_products = category_df.groupby('product_name')['amount'].sum().nlargest(5).reset_index()
    sns.barplot(data=top_products, x='amount', y='product_name', ax=axes[1, 0])
    axes[1, 0].set_title(f"{category} Top 5 商品營收")
    axes[1, 0].set_xlabel("總營收")
    axes[1, 0].set_ylabel("商品名稱")
    # 4. 訂單金額分佈
    sns.histplot(data=category_df, x='amount', bins=20, ax=axes[1, 1])
    axes[1, 1].set_title(f"{category} 訂單金額分佈")
    axes[1, 1].set_xlabel("訂單金額")
    axes[1, 1].set_ylabel("頻率")
    return fig
