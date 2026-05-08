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
    df = pd.read_csv("datasets/ecommerce/orders_enriched.csv",
                       parse_dates=["order_date"])
    
    category_counts = df.groupby('category')['order_id'].count().reset_index()

    fig, ax = plt.subplots()

    sns.barplot(data=category_counts, x='category', y='order_id', ax=ax, color='green')
    
    ax.set_title('Order Count by Category')

    return  fig


def green_hist_amount():
    """
    畫出訂單金額 (amount) 的分佈直方圖，分 20 個 bin
    回傳 matplotlib Figure 物件
    提示：sns.histplot(bins=20) 或 plt.hist()
    """
    # TODO: 你的程式碼
    df = pd.read_csv("datasets/ecommerce/orders_enriched.csv",
                       parse_dates=["order_date"])
    fig, ax = plt.subplots()
    sns.histplot(data=df['amount'],bins=20,ax=ax)

    return fig


def green_set_labels():
    """
    建立一個簡單的長條圖（內容不限），但必須設定：
    - 圖標題 (title)
    - X 軸標籤 (xlabel)
    - Y 軸標籤 (ylabel)
    回傳 matplotlib Figure 物件
    """
    # TODO: 你的程式碼
    df = pd.read_csv("datasets/ecommerce/orders_enriched.csv",
                       parse_dates=["order_date"])
    
    category_counts = df.groupby('category')['order_id'].count().reset_index()

    fig, ax = plt.subplots()

    sns.barplot(data=category_counts, x='category', y='order_id', ax=ax, color='green')
    
    ax.set_title('Order Count by Category')

    return  fig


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
    df = pd.read_csv("datasets/ecommerce/orders_enriched.csv",
                       parse_dates=["order_date"])
    df['month']    = df['order_date'].dt.month
    monthly_North = df.query("region == 'North'").groupby('month')['amount'].sum().reset_index()
    monthly_South = df.query("region == 'South'").groupby('month')['amount'].sum().reset_index()

    fig = plt.figure(figsize=(10, 4))
    sns.lineplot(data=monthly_North, x='month', y='amount', marker='o', linewidth=2)
    sns.lineplot(data=monthly_South, x='month', y='amount', marker='s', linewidth=2)
    plt.title('Line Region Trend', fontsize=14, fontweight='bold')
    plt.xlabel('Month')
    plt.ylabel('Revenue (NT$)')
    plt.ylabel('Revenue (NT$)')

    return  fig


def yellow_box_vip():
    """
    畫箱形圖：比較不同 VIP 等級 (vip_level) 的訂單金額分佈
    回傳 matplotlib Figure 物件
    提示：sns.boxplot(x='vip_level', y='amount', data=df)
    """
    # TODO: 你的程式碼
    df = pd.read_csv("datasets/ecommerce/orders_enriched.csv",
                parse_dates=["order_date"])
    
    fig = plt.figure(figsize=(9, 4))
    sns.boxplot(data=df, x='vip_level', y='amount', palette='Set2', hue='category', legend=False)
    plt.title('box_vip', fontweight='bold')
    plt.xlabel('vip_level')
    plt.ylabel('amount')
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.show()

    return  fig

def yellow_scatter_price_amount():
    """
    畫散佈圖：X=商品單價 (unit_price)，Y=訂單金額 (amount)
    回傳 matplotlib Figure 物件
    提示：plt.scatter() 或 sns.scatterplot()
    """
    # TODO: 你的程式碼
    df = pd.read_csv("datasets/ecommerce/orders_enriched.csv",
                parse_dates=["order_date"])
    
    fig = plt.figure(figsize=(9, 5))
    sns.scatterplot(data=df, x='unit_price', y='amount',
                hue='category', alpha=0.6, s=60)
    plt.title('scatter price amount', fontweight='bold')
    plt.xlabel('Unit Price')
    plt.ylabel('Amount')
    plt.legend(bbox_to_anchor=(1.02, 1), loc='upper left')
    plt.tight_layout()
    plt.show()

    return  fig 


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
    df = pd.read_csv("datasets/ecommerce/orders_enriched.csv",
                parse_dates=["order_date"])
    df['month']    = df['order_date'].dt.month
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    monthly_Electronics = df.query("category == 'Electronics'").groupby('month')['amount'].sum().reset_index()

    sns.lineplot(data=monthly_Electronics, x='month', y='amount', marker='o', linewidth=2,color='brown', ax=axes[0, 0])
    plt.title('category dashboard', fontsize=14, fontweight='bold')
    plt.xlabel('Month')
    plt.ylabel('Revenue (NT$)')


    monthly_Electronics1 = df.query("category == 'Electronics'").groupby('region')['amount'].sum().sort_values(ascending=False).reset_index()

    sns.barplot(data=monthly_Electronics1, x='region', y='amount', palette='viridis', hue='region', legend=False, ax=axes[0, 1])
    plt.title('Revenue by Electronics', fontweight='bold')
    plt.xlabel('Region')
    plt.ylabel('Revenue (NT$)')


    monthly_Electronics2 = df.query("category == 'Electronics'").groupby('product_name')['amount'].sum().sort_values(ascending=False).reset_index().head()

    sns.barplot(data=monthly_Electronics2, x='amount', y='product_name', color= 'green',ax=axes[1, 0])
    plt.title('Revenue by Electronics', fontweight='bold')
    plt.xlabel('Region')
    plt.ylabel('Revenue (NT$)')    


    monthly_Electronics3 = df.query("category == 'Electronics'").groupby('product_name')['amount'].sum().sort_values(ascending=False).reset_index()

    sns.histplot(data=monthly_Electronics3,x='amount',y='product_name',bins=20, color='pink', ax=axes[1, 1])

    plt.tight_layout()


    return fig





