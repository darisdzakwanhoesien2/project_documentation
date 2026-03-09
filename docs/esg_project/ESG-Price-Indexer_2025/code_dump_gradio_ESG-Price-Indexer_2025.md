# 📦 Full Code Dump — `esg_project/ESG-Price-Indexer_2025`

> Auto-generated snapshot of the entire codebase

---

## 📁 `README.md`

```markdown
---
title: ESG-Price-Indexer 2025
emoji: 📚
colorFrom: blue
colorTo: gray
sdk: gradio
sdk_version: 5.42.0
app_file: app.py
pinned: false
license: other
---

Check out the configuration reference at https://huggingface.co/docs/hub/spaces-config-reference
```

## 📁 `app.py`

```python
import gradio as gr
import requests
from bs4 import BeautifulSoup
import pandas as pd
import re
import yfinance as yf
from datetime import datetime, timedelta
import time
import warnings
import io
import os
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side

# 忽略yfinance的警告訊息
warnings.filterwarnings('ignore')

def scrape_single_page(url):
    """
    爬取單一頁面的公司資料並返回 DataFrame
    """
    try:
        # 設定請求標頭，模擬瀏覽器請求
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

        # 發送 GET 請求
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # 檢查請求是否成功
        response.encoding = 'utf-8'  # 設定編碼

        # 使用 BeautifulSoup 解析 HTML
        soup = BeautifulSoup(response.text, 'html.parser')

        # 儲存資料的列表
        data = []

        # 找到所有表格行（根據您提供的 HTML 結構）
        tables = soup.find_all('table')

        if not tables:
            # 如果沒有標準表格，嘗試找到包含資料的 tr 標籤
            rows = soup.find_all('tr')
        else:
            # 從第一個表格中找到所有行
            rows = tables[0].find_all('tr')

        for row in rows:
            cells = row.find_all(['td', 'th'])
            if len(cells) >= 3:  # 確保至少有 3 個欄位
                # 提取編號
                number_cell = cells[0]
                number = number_cell.get_text(strip=True)

                # 提取公司代碼和ESG網址
                code_cell = cells[1]
                code_link = code_cell.find('a')
                if code_link:
                    company_code = code_link.get_text(strip=True)
                    esg_url = code_link.get('href', '')
                else:
                    company_code = code_cell.get_text(strip=True)
                    esg_url = ''

                # 提取公司名稱
                name_cell = cells[2]
                name_link = name_cell.find('a')
                if name_link:
                    company_name = name_link.get_text(strip=True)
                    # 如果公司代碼沒有連結，嘗試從公司名稱連結獲取ESG網址
                    if not esg_url:
                        esg_url = name_link.get('href', '')
                else:
                    company_name = name_cell.get_text(strip=True)

                # 只保留有效的數據行（跳過標題行）
                if number.isdigit() and company_code.isdigit():
                    data.append({
                        '編號': int(number),
                        '公司代碼': company_code,
                        '公司名稱': company_name,
                        'ESG網址': esg_url
                    })

        # 如果上述方法沒有找到資料，嘗試更通用的方法
        if not data:
            # 尋找所有包含數字的 td 標籤作為編號
            number_tds = soup.find_all('td', string=re.compile(r'^\d+$'))

            for td in number_tds:
                row = td.parent
                cells = row.find_all('td')

                if len(cells) >= 3:
                    number = cells[0].get_text(strip=True)

                    # 查找公司代碼和ESG網址（通常在連結中）
                    code_link = cells[1].find('a')
                    if code_link:
                        company_code = code_link.get_text(strip=True)
                        esg_url = code_link.get('href', '')
                    else:
                        company_code = cells[1].get_text(strip=True)
                        esg_url = ''

                    # 查找公司名稱
                    name_link = cells[2].find('a')
                    if name_link:
                        company_name = name_link.get_text(strip=True)
                        # 如果公司代碼沒有連結，嘗試從公司名稱連結獲取ESG網址
                        if not esg_url:
                            esg_url = name_link.get('href', '')
                    else:
                        company_name = cells[2].get_text(strip=True)

                    if number.isdigit():
                        data.append({
                            '編號': int(number),
                            '公司代碼': company_code,
                            '公司名稱': company_name,
                            'ESG網址': esg_url
                        })

        # 轉換為 DataFrame
        df = pd.DataFrame(data)

        # 去除重複項目
        df = df.drop_duplicates().reset_index(drop=True)

        return df

    except requests.RequestException as e:
        return pd.DataFrame(), f"請求錯誤 ({url}): {e}"
    except Exception as e:
        return pd.DataFrame(), f"解析錯誤 ({url}): {e}"

def scrape_multiple_pages(base_url_pattern, offsets, progress=gr.Progress()):
    """
    爬取多個頁面的資料並合併
    """
    all_data = []
    messages = []

    progress(0, desc="開始爬取資料...")

    total_pages = len(offsets)

    for i, offset in enumerate(offsets):
        url = base_url_pattern.format(offset)
        progress((i+1)/total_pages, desc=f"正在爬取第 {i+1}/{total_pages} 頁 (offset={offset})")

        result = scrape_single_page(url)
        if isinstance(result, tuple):
            df, error_msg = result
            messages.append(f"頁面 {i+1} (offset={offset}): {error_msg}")
        else:
            df = result
            if not df.empty:
                messages.append(f"頁面 {i+1} (offset={offset}): 成功獲取 {len(df)} 筆資料")
                all_data.append(df)
            else:
                messages.append(f"頁面 {i+1} (offset={offset}): 該頁面無資料")

        time.sleep(0.5)  # 避免過於頻繁的請求

    if all_data:
        # 合併所有資料
        combined_df = pd.concat(all_data, ignore_index=True)

        # 去除重複項目（如果有的話）
        combined_df = combined_df.drop_duplicates().reset_index(drop=True)

        # 按編號排序
        combined_df = combined_df.sort_values('編號').reset_index(drop=True)

        progress(1.0, desc="爬取完成！")
        return combined_df, "\n".join(messages)
    else:
        return pd.DataFrame(), "\n".join(messages)

def get_stock_data(stock_code, company_name, period_days=90):
    """
    使用yfinance獲取單一股票的歷史資料
    """
    try:
        # 台股需要加上.TW後綴
        ticker_symbol = f"{stock_code}.TW"

        # 計算開始日期
        end_date = datetime.now()
        start_date = end_date - timedelta(days=period_days)

        # 獲取股票資料
        stock = yf.Ticker(ticker_symbol)
        hist = stock.history(start=start_date, end=end_date)

        if hist.empty:
            return pd.DataFrame()

        # 重設索引，將日期變為欄位
        hist.reset_index(inplace=True)

        # 格式化日期
        hist['Date'] = hist['Date'].dt.strftime('%Y-%m-%d')

        # 四捨五入數值到小數點後2位
        numeric_columns = ['Open', 'High', 'Low', 'Close', 'Volume']
        for col in numeric_columns:
            if col in hist.columns:
                if col == 'Volume':
                    hist[col] = hist[col].astype(int)
                else:
                    hist[col] = hist[col].round(2)

        # 重新命名欄位為中文
        column_mapping = {
            'Date': '日期',
            'Open': '開盤價',
            'High': '最高價',
            'Low': '最低價',
            'Close': '收盤價',
            'Volume': '成交量',
            'Dividends': '股息',
            'Stock Splits': '股票分割'
        }

        hist = hist.rename(columns=column_mapping)

        # 只保留需要的欄位
        required_columns = ['日期', '開盤價', '最高價', '最低價', '收盤價', '成交量']
        hist = hist[[col for col in required_columns if col in hist.columns]]

        return hist

    except Exception as e:
        return pd.DataFrame()

def create_styled_excel(company_df, include_stock_data=False, period_days=90, progress=gr.Progress()):
    """
    創建樣式化的Excel檔案
    """
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

    if include_stock_data:
        excel_filename = f"company_stock_data_{timestamp}.xlsx"
        progress(0, desc="開始創建包含股價資料的Excel檔案...")
    else:
        excel_filename = f"styled_company_list_{timestamp}.xlsx"
        progress(0, desc="開始創建樣式化公司清單...")

    # 創建Excel writer物件
    with pd.ExcelWriter(excel_filename, engine='openpyxl') as writer:

        # 寫入公司資訊到工作表
        company_df.to_excel(writer, sheet_name='公司清單', index=False)

        # 格式化工作表
        workbook = writer.book
        worksheet = writer.sheets['公司清單']

        # 設定樣式
        blue_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
        white_font = Font(color='FFFFFF', bold=True, size=12)
        yellow_fill = PatternFill(start_color='FFFF99', end_color='FFFF99', fill_type='solid')
        white_fill = PatternFill(start_color='FFFFFF', end_color='FFFFFF', fill_type='solid')
        black_font = Font(color='000000', size=11)
        center_alignment = Alignment(horizontal='center', vertical='center')
        thin_border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )

        # 找到目標欄位的索引
        target_columns = ['編號', '公司代碼', '公司名稱']
        target_col_indices = []

        for col_name in target_columns:
            if col_name in company_df.columns:
                col_idx = list(company_df.columns).index(col_name) + 1  # Excel是1-based索引
                target_col_indices.append(col_idx)

        # 設定標題行樣式（藍色背景，白色字體）
        for col_idx in range(1, len(company_df.columns) + 1):
            cell = worksheet.cell(row=1, column=col_idx)
            cell.font = white_font if col_idx in target_col_indices else Font(bold=True, size=12)
            cell.fill = blue_fill if col_idx in target_col_indices else PatternFill(start_color='D9D9D9', end_color='D9D9D9', fill_type='solid')
            cell.alignment = center_alignment
            cell.border = thin_border

        # 設定資料行的樣式
        for row_idx in range(2, len(company_df) + 2):  # 從第2行開始（跳過標題）
            for col_idx in range(1, len(company_df.columns) + 1):
                cell = worksheet.cell(row=row_idx, column=col_idx)
                cell.border = thin_border
                cell.font = black_font

                if col_idx in target_col_indices:
                    # 目標欄位使用跳格樣式
                    if (row_idx - 2) % 2 == 1:  # 奇數行（0-based）使用黃色
                        cell.fill = yellow_fill
                    else:
                        cell.fill = white_fill
                    cell.alignment = center_alignment
                else:
                    # 其他欄位保持預設樣式
                    cell.alignment = Alignment(horizontal='left', vertical='center')

        # 自動調整欄寬
        for column in worksheet.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 3, 50)  # 限制最大寬度為50
            worksheet.column_dimensions[column_letter].width = adjusted_width

        # 設定行高
        for row in range(1, len(company_df) + 2):
            worksheet.row_dimensions[row].height = 25

        # 如果需要包含股價資料
        if include_stock_data:
            total_companies = len(company_df)
            successful_companies = 0
            failed_companies = []

            # 逐一獲取每家公司的股價資料
            for index, row in company_df.iterrows():
                stock_code = str(row['公司代碼']).strip()
                company_name = str(row['公司名稱']).strip()

                progress((index + 1) / total_companies * 0.9,
                        desc=f"處理股價資料 {index + 1}/{total_companies}: {stock_code} ({company_name})")

                # 獲取股價資料
                stock_data = get_stock_data(stock_code, company_name, period_days)

                if not stock_data.empty:
                    # 創建工作表名稱（Excel工作表名稱有31字符限制）
                    sheet_name = f"{stock_code}_{company_name}"
                    if len(sheet_name) > 31:
                        sheet_name = f"{stock_code}_{company_name[:20]}"

                    # 確保工作表名稱不包含非法字符
                    invalid_chars = ['\\', '/', '*', '[', ']', ':', '?']
                    for char in invalid_chars:
                        sheet_name = sheet_name.replace(char, '_')

                    try:
                        # 寫入股價資料到獨立工作表
                        stock_data.to_excel(writer, sheet_name=sheet_name, index=False)
                        successful_companies += 1

                    except Exception as e:
                        failed_companies.append(f"{stock_code} ({company_name})")
                else:
                    failed_companies.append(f"{stock_code} ({company_name})")

                # 添加延遲避免過於頻繁的請求
                time.sleep(0.5)

            # 創建統計摘要工作表
            summary_data = {
                '項目': [
                    '總公司數',
                    '成功獲取股價公司數',
                    '失敗公司數',
                    '成功率',
                    '資料期間',
                    '創建時間'
                ],
                '數值': [
                    total_companies,
                    successful_companies,
                    len(failed_companies),
                    f"{(successful_companies/total_companies*100):.1f}%" if total_companies > 0 else "0%",
                    f"最近{period_days}天",
                    datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                ]
            }

            summary_df = pd.DataFrame(summary_data)
            summary_df.to_excel(writer, sheet_name='統計摘要', index=False)

            # 如果有失敗的公司，創建失敗清單工作表
            if failed_companies:
                failed_df = pd.DataFrame({'失敗公司': failed_companies})
                failed_df.to_excel(writer, sheet_name='失敗清單', index=False)

    progress(1.0, desc="Excel檔案創建完成！")
    return excel_filename

def main_scrape_function(url_pattern, offset_input, include_stock, stock_days, progress=gr.Progress()):
    """
    主要的爬取函數，供 Gradio 界面調用
    """
    try:
        progress(0, desc="開始處理參數...")

        # 解析 offset 輸入
        if ',' in offset_input:
            offsets = [int(x.strip()) for x in offset_input.split(',')]
        else:
            # 如果只有一個數字，生成序列
            max_offset = int(offset_input)
            offsets = list(range(0, max_offset + 1, 30))

        progress(0.1, desc="開始爬取資料...")

        # 爬取資料
        df, scrape_messages = scrape_multiple_pages(url_pattern, offsets, progress)

        if df.empty:
            return None, None, "爬取失敗，未獲得任何資料。\n\n詳細訊息：\n" + scrape_messages

        progress(0.8, desc="開始創建Excel檔案...")

        # 創建 Excel 檔案
        excel_filename = create_styled_excel(df, include_stock, stock_days, progress)

        # 生成統計資訊
        stats_info = f"""
爬取完成！

📊 統計資訊：
• 總筆數: {len(df)}
• 編號範圍: {df['編號'].min()} - {df['編號'].max()}
• 公司代碼範圍: {df['公司代碼'].min()} - {df['公司代碼'].max()}
• 有ESG網址的公司: {len(df[df['ESG網址'] != ''])} 家
• 無ESG網址的公司: {len(df[df['ESG網址'] == ''])} 家

📄 檔案資訊：
• Excel檔案: {excel_filename}
• 包含股價資料: {'是' if include_stock else '否'}
• 股價資料天數: {stock_days} 天 (如果包含)

🔍 爬取詳情：
{scrape_messages}
        """

        progress(1.0, desc="完成！")
        return df, excel_filename, stats_info

    except Exception as e:
        return None, None, f"執行錯誤: {str(e)}"

def download_file(filename):
    """
    提供檔案下載
    """
    if filename and os.path.exists(filename):
        return filename
    return None

# 建立 Gradio 界面
def create_interface():
    with gr.Blocks(title="公司資料爬蟲工具", theme=gr.themes.Soft()) as interface:

        gr.Markdown("""
        # 📈 公司資料爬蟲工具

        這個工具可以幫您從指定網站爬取公司資料，並可選擇性地獲取股價資訊，最後生成格式化的Excel檔案。
        """)

        with gr.Row():
            with gr.Column(scale=2):
                gr.Markdown("### 🔧 設定參數")

                url_input = gr.Textbox(
                    label="URL 模式",
                    value="https://cgc.twse.com.tw/front/chPage?offset={}&max=30&format=",
                    placeholder="輸入包含 {} 佔位符的URL模式",
                    info="URL中的{}會被offset值替換"
                )

                offset_input = gr.Textbox(
                    label="Offset 值",
                    value="0,30,60,90,120",
                    placeholder="例如: 0,30,60,90,120 或直接輸入最大值如 120",
                    info="可以用逗號分隔多個值，或輸入單一最大值"
                )

                with gr.Row():
                    include_stock = gr.Checkbox(
                        label="包含股價資料",
                        value=False,
                        info="是否獲取每家公司的股價資料"
                    )

                    stock_days = gr.Slider(
                        minimum=30,
                        maximum=365,
                        value=90,
                        step=1,
                        label="股價資料天數",
                        info="獲取最近幾天的股價資料"
                    )

                scrape_btn = gr.Button("🚀 開始爬取", variant="primary", size="lg")

            with gr.Column(scale=1):
                gr.Markdown("### 📋 使用說明")
                gr.Markdown("""
                1. **URL模式**: 輸入目標網站的URL，使用{}作為offset的佔位符
                2. **Offset值**:
                   - 用逗號分隔: `0,30,60,90,120`
                   - 或單一最大值: `120` (會自動生成0,30,60,90,120)
                3. **股價資料**: 勾選後會獲取每家公司的股價資訊
                4. **天數**: 設定獲取最近幾天的股價資料
                5. 點擊開始爬取，等待完成後下載Excel檔案
                """)

        gr.Markdown("### 📊 爬取結果")

        with gr.Row():
            with gr.Column():
                result_info = gr.Textbox(
                    label="執行狀態",
                    lines=15,
                    max_lines=20,
                    interactive=False
                )

            with gr.Column():
                data_preview = gr.Dataframe(
                    label="資料預覽",
                    interactive=False
                )

        with gr.Row():
            download_btn = gr.File(
                label="📁 下載Excel檔案",
                interactive=False,
                visible=False
            )

        # 設定事件處理
        def update_download_visibility(filename):
            if filename:
                return gr.update(visible=True, value=filename)
            return gr.update(visible=False)

        scrape_btn.click(
            fn=main_scrape_function,
            inputs=[url_input, offset_input, include_stock, stock_days],
            outputs=[data_preview, download_btn, result_info]
        ).then(
            fn=update_download_visibility,
            inputs=[download_btn],
            outputs=[download_btn]
        )

        gr.Markdown("""
        ### 📝 注意事項
        - 爬取過程中會自動添加延遲，避免對目標服務器造成負擔
        - 股價資料來源為 Yahoo Finance，需要網路連接
        - 生成的Excel檔案包含樣式格式化
        - 請確保遵守目標網站的使用條款
        """)

    return interface

# 啟動應用
if __name__ == "__main__":
    # 創建界面
    app = create_interface()

    # 啟動服務
    app.launch(
        server_name="0.0.0.0",  # 允許外部訪問
        server_port=7860,       # 指定端口
        share=False,            # 是否創建公共分享連結
        debug=True              # 開啟調試模式
    )
```

## 📁 `requirements.txt`

```
gradio>=4.0.0
requests>=2.31.0
beautifulsoup4>=4.12.2
pandas>=2.1.1
yfinance>=0.2.31
openpyxl>=3.1.2
lxml>=4.9.3
```
