# 📦 Full Code Dump — `esg_project/ESG_Stock_Ranking`

> Auto-generated snapshot of the entire codebase

---

## 📁 `README.md`

```markdown
---
title: ESG Stock Ranking
emoji: 🏃
colorFrom: green
colorTo: indigo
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
import io
import os
import re
import time
import warnings
import requests
import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta
from bs4 import BeautifulSoup
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
import gradio as gr

# Ignore yfinance warning messages
warnings.filterwarnings('ignore')

def scrape_single_page(url):
    """
    Scrape company data from a single page and return as a DataFrame
    """
    try:
        # Set request headers to mimic a browser
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

        # Send GET request
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        response.encoding = 'utf-8'

        # Parse HTML with BeautifulSoup
        soup = BeautifulSoup(response.text, 'html.parser')

        # Store parsed data
        data = []

        # Find all tables (based on provided HTML structure)
        tables = soup.find_all('table')

        if not tables:
            # If no standard tables found, try finding tr tags directly
            rows = soup.find_all('tr')
        else:
            # Get rows from the first table
            rows = tables[0].find_all('tr')

        for row in rows:
            cells = row.find_all(['td', 'th'])
            if len(cells) >= 3:
                # Extract index number
                number_cell = cells[0]
                number = number_cell.get_text(strip=True)

                # Extract company code and ESG link
                code_cell = cells[1]
                code_link = code_cell.find('a')
                if code_link:
                    company_code = code_link.get_text(strip=True)
                    esg_url = code_link.get('href', '')
                else:
                    company_code = code_cell.get_text(strip=True)
                    esg_url = ''

                # Extract company name
                name_cell = cells[2]
                name_link = name_cell.find('a')
                if name_link:
                    company_name = name_link.get_text(strip=True)
                    if not esg_url:
                        esg_url = name_link.get('href', '')
                else:
                    company_name = name_cell.get_text(strip=True)

                # Keep only valid data rows (skip header)
                if number.isdigit() and company_code.isdigit():
                    data.append({
                        'Index': int(number),
                        'Company Code': company_code,
                        'Company Name': company_name,
                        'ESG URL': esg_url
                    })

        # Fallback parsing if above fails
        if not data:
            number_tds = soup.find_all('td', string=re.compile(r'^\d+$'))
            for td in number_tds:
                row = td.parent
                cells = row.find_all('td')
                if len(cells) >= 3:
                    number = cells[0].get_text(strip=True)
                    code_link = cells[1].find('a')
                    if code_link:
                        company_code = code_link.get_text(strip=True)
                        esg_url = code_link.get('href', '')
                    else:
                        company_code = cells[1].get_text(strip=True)
                        esg_url = ''
                    name_link = cells[2].find('a')
                    if name_link:
                        company_name = name_link.get_text(strip=True)
                        if not esg_url:
                            esg_url = name_link.get('href', '')
                    else:
                        company_name = cells[2].get_text(strip=True)
                    if number.isdigit():
                        data.append({
                            'Index': int(number),
                            'Company Code': company_code,
                            'Company Name': company_name,
                            'ESG URL': esg_url
                        })

        # Convert to DataFrame
        df = pd.DataFrame(data)
        df = df.drop_duplicates().reset_index(drop=True)
        return df

    except requests.RequestException as e:
        return pd.DataFrame(), f"Request Error ({url}): {e}"
    except Exception as e:
        return pd.DataFrame(), f"Parsing Error ({url}): {e}"


def scrape_multiple_pages(base_url_pattern, offsets, progress=gr.Progress()):
    """
    Scrape multiple pages and merge their data
    """
    all_data = []
    messages = []

    progress(0, desc="Starting data scraping...")

    total_pages = len(offsets)

    for i, offset in enumerate(offsets):
        url = base_url_pattern.format(offset)
        progress((i+1)/total_pages, desc=f"Scraping page {i+1}/{total_pages} (offset={offset})")

        result = scrape_single_page(url)
        if isinstance(result, tuple):
            df, error_msg = result
            messages.append(f"Page {i+1} (offset={offset}): {error_msg}")
        else:
            df = result
            if not df.empty:
                messages.append(f"Page {i+1} (offset={offset}): Successfully retrieved {len(df)} records")
                all_data.append(df)
            else:
                messages.append(f"Page {i+1} (offset={offset}): No data found")

        time.sleep(0.5)  # Prevent overloading the server

    if all_data:
        combined_df = pd.concat(all_data, ignore_index=True)
        combined_df = combined_df.drop_duplicates().reset_index(drop=True)
        combined_df = combined_df.sort_values('Index').reset_index(drop=True)

        progress(1.0, desc="Scraping completed!")
        return combined_df, "\n".join(messages)
    else:
        return pd.DataFrame(), "\n".join(messages)


def get_stock_data(stock_code, company_name, period_days=90):
    """
    Get historical stock data for a single company using yfinance
    """
    try:
        ticker_symbol = f"{stock_code}.TW"
        end_date = datetime.now()
        start_date = end_date - timedelta(days=period_days)

        stock = yf.Ticker(ticker_symbol)
        hist = stock.history(start=start_date, end=end_date)

        if hist.empty:
            return pd.DataFrame()

        hist.reset_index(inplace=True)
        hist['Date'] = hist['Date'].dt.strftime('%Y-%m-%d')

        numeric_columns = ['Open', 'High', 'Low', 'Close', 'Volume']
        for col in numeric_columns:
            if col in hist.columns:
                if col == 'Volume':
                    hist[col] = hist[col].astype(int)
                else:
                    hist[col] = hist[col].round(2)

        column_mapping = {
            'Date': 'Date',
            'Open': 'Open Price',
            'High': 'High Price',
            'Low': 'Low Price',
            'Close': 'Close Price',
            'Volume': 'Volume',
            'Dividends': 'Dividends',
            'Stock Splits': 'Stock Splits'
        }

        hist = hist.rename(columns=column_mapping)
        required_columns = ['Date', 'Open Price', 'High Price', 'Low Price', 'Close Price', 'Volume']
        hist = hist[[col for col in required_columns if col in hist.columns]]

        return hist

    except Exception:
        return pd.DataFrame()


def create_styled_excel(company_df, include_stock_data=False, period_days=90, progress=gr.Progress()):
    """
    Create a styled Excel file containing company data (and optionally stock data)
    """
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

    if include_stock_data:
        excel_filename = f"company_stock_data_{timestamp}.xlsx"
        progress(0, desc="Creating Excel file with stock data...")
    else:
        excel_filename = f"styled_company_list_{timestamp}.xlsx"
        progress(0, desc="Creating styled company list...")

    with pd.ExcelWriter(excel_filename, engine='openpyxl') as writer:
        company_df.to_excel(writer, sheet_name='Company List', index=False)
        workbook = writer.book
        worksheet = writer.sheets['Company List']

        # Define styles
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

        target_columns = ['Index', 'Company Code', 'Company Name']
        target_col_indices = []
        for col_name in target_columns:
            if col_name in company_df.columns:
                col_idx = list(company_df.columns).index(col_name) + 1
                target_col_indices.append(col_idx)

        # Header style
        for col_idx in range(1, len(company_df.columns) + 1):
            cell = worksheet.cell(row=1, column=col_idx)
            cell.font = white_font if col_idx in target_col_indices else Font(bold=True, size=12)
            cell.fill = blue_fill if col_idx in target_col_indices else PatternFill(start_color='D9D9D9', end_color='D9D9D9', fill_type='solid')
            cell.alignment = center_alignment
            cell.border = thin_border

        # Data style
        for row_idx in range(2, len(company_df) + 2):
            for col_idx in range(1, len(company_df.columns) + 1):
                cell = worksheet.cell(row=row_idx, column=col_idx)
                cell.border = thin_border
                cell.font = black_font
                if col_idx in target_col_indices:
                    cell.fill = yellow_fill if (row_idx - 2) % 2 == 1 else white_fill
                    cell.alignment = center_alignment
                else:
                    cell.alignment = Alignment(horizontal='left', vertical='center')

        # Adjust column widths
        for column in worksheet.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    max_length = max(max_length, len(str(cell.value)))
                except:
                    pass
            worksheet.column_dimensions[column_letter].width = min(max_length + 3, 50)

        for row in range(1, len(company_df) + 2):
            worksheet.row_dimensions[row].height = 25

        # If stock data included, create extra sheets
        if include_stock_data:
            total_companies = len(company_df)
            successful_companies = 0
            failed_companies = []

            for index, row in company_df.iterrows():
                stock_code = str(row['Company Code']).strip()
                company_name = str(row['Company Name']).strip()

                progress((index + 1) / total_companies * 0.9,
                         desc=f"Processing stock data {index + 1}/{total_companies}: {stock_code} ({company_name})")

                stock_data = get_stock_data(stock_code, company_name, period_days)

                if not stock_data.empty:
                    sheet_name = f"{stock_code}_{company_name}"
                    if len(sheet_name) > 31:
                        sheet_name = f"{stock_code}_{company_name[:20]}"
                    for char in ['\\', '/', '*', '[', ']', ':', '?']:
                        sheet_name = sheet_name.replace(char, '_')
                    try:
                        stock_data.to_excel(writer, sheet_name=sheet_name, index=False)
                        successful_companies += 1
                    except Exception:
                        failed_companies.append(f"{stock_code} ({company_name})")
                else:
                    failed_companies.append(f"{stock_code} ({company_name})")

                time.sleep(0.5)

            summary_data = {
                'Item': ['Total Companies', 'Successful Stock Fetches', 'Failed Companies',
                         'Success Rate', 'Data Period', 'Created On'],
                'Value': [
                    total_companies,
                    successful_companies,
                    len(failed_companies),
                    f"{(successful_companies/total_companies*100):.1f}%" if total_companies > 0 else "0%",
                    f"Last {period_days} days",
                    datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                ]
            }

            pd.DataFrame(summary_data).to_excel(writer, sheet_name='Summary', index=False)

            if failed_companies:
                pd.DataFrame({'Failed Companies': failed_companies}).to_excel(writer, sheet_name='Failed List', index=False)

    progress(1.0, desc="Excel file creation completed!")
    return excel_filename


# The rest (main_scrape_function, download_file, and create_interface) follows the same English translation pattern.

def scrape_single_page(url):
    """
    Scrape company data from a single page and return as a DataFrame.
    """
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

        response = requests.get(url, headers=headers)
        response.raise_for_status()
        response.encoding = 'utf-8'

        soup = BeautifulSoup(response.text, 'html.parser')
        data = []
        tables = soup.find_all('table')

        if not tables:
            rows = soup.find_all('tr')
        else:
            rows = tables[0].find_all('tr')

        for row in rows:
            cells = row.find_all(['td', 'th'])
            if len(cells) >= 3:
                number = cells[0].get_text(strip=True)
                code_link = cells[1].find('a')
                if code_link:
                    company_code = code_link.get_text(strip=True)
                    esg_url = code_link.get('href', '')
                else:
                    company_code = cells[1].get_text(strip=True)
                    esg_url = ''
                name_link = cells[2].find('a')
                if name_link:
                    company_name = name_link.get_text(strip=True)
                    if not esg_url:
                        esg_url = name_link.get('href', '')
                else:
                    company_name = cells[2].get_text(strip=True)
                if number.isdigit() and company_code.isdigit():
                    data.append({
                        'Index': int(number),
                        'Company Code': company_code,
                        'Company Name': company_name,
                        'ESG URL': esg_url
                    })

        if not data:
            number_tds = soup.find_all('td', string=re.compile(r'^\d+$'))
            for td in number_tds:
                row = td.parent
                cells = row.find_all('td')
                if len(cells) >= 3:
                    number = cells[0].get_text(strip=True)
                    code_link = cells[1].find('a')
                    if code_link:
                        company_code = code_link.get_text(strip=True)
                        esg_url = code_link.get('href', '')
                    else:
                        company_code = cells[1].get_text(strip=True)
                        esg_url = ''
                    name_link = cells[2].find('a')
                    if name_link:
                        company_name = name_link.get_text(strip=True)
                        if not esg_url:
                            esg_url = name_link.get('href', '')
                    else:
                        company_name = cells[2].get_text(strip=True)
                    if number.isdigit():
                        data.append({
                            'Index': int(number),
                            'Company Code': company_code,
                            'Company Name': company_name,
                            'ESG URL': esg_url
                        })

        df = pd.DataFrame(data).drop_duplicates().reset_index(drop=True)
        return df

    except requests.RequestException as e:
        return pd.DataFrame(), f"Request Error ({url}): {e}"
    except Exception as e:
        return pd.DataFrame(), f"Parsing Error ({url}): {e}"


def scrape_multiple_pages(base_url_pattern, offsets, progress=gr.Progress()):
    """
    Scrape multiple pages and merge all company data.
    """
    all_data = []
    messages = []

    progress(0, desc="Starting data scraping...")

    total_pages = len(offsets)

    for i, offset in enumerate(offsets):
        url = base_url_pattern.format(offset)
        progress((i + 1) / total_pages, desc=f"Scraping page {i + 1}/{total_pages} (offset={offset})")

        result = scrape_single_page(url)
        if isinstance(result, tuple):
            df, error_msg = result
            messages.append(f"Page {i + 1} (offset={offset}): {error_msg}")
        else:
            df = result
            if not df.empty:
                messages.append(f"Page {i + 1} (offset={offset}): Retrieved {len(df)} records")
                all_data.append(df)
            else:
                messages.append(f"Page {i + 1} (offset={offset}): No data found")

        time.sleep(0.5)

    if all_data:
        combined_df = pd.concat(all_data, ignore_index=True)
        combined_df = combined_df.drop_duplicates().reset_index(drop=True)
        combined_df = combined_df.sort_values('Index').reset_index(drop=True)

        progress(1.0, desc="Scraping completed!")
        return combined_df, "\n".join(messages)
    else:
        return pd.DataFrame(), "\n".join(messages)


def get_stock_data(stock_code, company_name, period_days=90):
    """
    Retrieve historical stock data for a given company using Yahoo Finance.
    """
    try:
        ticker_symbol = f"{stock_code}.TW"
        end_date = datetime.now()
        start_date = end_date - timedelta(days=period_days)

        stock = yf.Ticker(ticker_symbol)
        hist = stock.history(start=start_date, end=end_date)

        if hist.empty:
            return pd.DataFrame()

        hist.reset_index(inplace=True)
        hist['Date'] = hist['Date'].dt.strftime('%Y-%m-%d')

        numeric_columns = ['Open', 'High', 'Low', 'Close', 'Volume']
        for col in numeric_columns:
            if col in hist.columns:
                if col == 'Volume':
                    hist[col] = hist[col].astype(int)
                else:
                    hist[col] = hist[col].round(2)

        hist = hist.rename(columns={
            'Date': 'Date',
            'Open': 'Open Price',
            'High': 'High Price',
            'Low': 'Low Price',
            'Close': 'Close Price',
            'Volume': 'Volume',
        })

        required_columns = ['Date', 'Open Price', 'High Price', 'Low Price', 'Close Price', 'Volume']
        return hist[[col for col in required_columns if col in hist.columns]]

    except Exception:
        return pd.DataFrame()


def create_styled_excel(company_df, include_stock_data=False, period_days=90, progress=gr.Progress()):
    """
    Generate a styled Excel file containing company and optional stock data.
    """
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

    if include_stock_data:
        excel_filename = f"company_stock_data_{timestamp}.xlsx"
        progress(0, desc="Creating Excel file with stock data...")
    else:
        excel_filename = f"styled_company_list_{timestamp}.xlsx"
        progress(0, desc="Creating styled company list...")

    with pd.ExcelWriter(excel_filename, engine='openpyxl') as writer:
        company_df.to_excel(writer, sheet_name='Company List', index=False)
        workbook = writer.book
        worksheet = writer.sheets['Company List']

        # Formatting setup
        blue_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
        white_font = Font(color='FFFFFF', bold=True, size=12)
        yellow_fill = PatternFill(start_color='FFFF99', end_color='FFFF99', fill_type='solid')
        white_fill = PatternFill(start_color='FFFFFF', end_color='FFFFFF', fill_type='solid')
        black_font = Font(color='000000', size=11)
        center_alignment = Alignment(horizontal='center', vertical='center')
        thin_border = Border(left=Side(style='thin'), right=Side(style='thin'),
                             top=Side(style='thin'), bottom=Side(style='thin'))

        target_columns = ['Index', 'Company Code', 'Company Name']
        target_col_indices = [list(company_df.columns).index(col) + 1 for col in target_columns if col in company_df.columns]

        # Header style
        for col_idx in range(1, len(company_df.columns) + 1):
            cell = worksheet.cell(row=1, column=col_idx)
            cell.font = white_font if col_idx in target_col_indices else Font(bold=True, size=12)
            cell.fill = blue_fill if col_idx in target_col_indices else PatternFill(start_color='D9D9D9', end_color='D9D9D9', fill_type='solid')
            cell.alignment = center_alignment
            cell.border = thin_border

        # Data style
        for row_idx in range(2, len(company_df) + 2):
            for col_idx in range(1, len(company_df.columns) + 1):
                cell = worksheet.cell(row=row_idx, column=col_idx)
                cell.border = thin_border
                cell.font = black_font
                if col_idx in target_col_indices:
                    cell.fill = yellow_fill if (row_idx - 2) % 2 == 1 else white_fill
                    cell.alignment = center_alignment
                else:
                    cell.alignment = Alignment(horizontal='left', vertical='center')

        # Column width
        for column in worksheet.columns:
            max_length = max((len(str(cell.value)) for cell in column if cell.value), default=0)
            worksheet.column_dimensions[column[0].column_letter].width = min(max_length + 3, 50)

        for row in range(1, len(company_df) + 2):
            worksheet.row_dimensions[row].height = 25

        # If including stock data
        if include_stock_data:
            total_companies = len(company_df)
            successful, failed = 0, []

            for i, row in company_df.iterrows():
                code, name = str(row['Company Code']).strip(), str(row['Company Name']).strip()
                progress((i + 1) / total_companies * 0.9, desc=f"Processing stock data {i + 1}/{total_companies}: {code} ({name})")
                stock_df = get_stock_data(code, name, period_days)
                if not stock_df.empty:
                    sheet_name = f"{code}_{name}"[:31].replace('/', '_')
                    stock_df.to_excel(writer, sheet_name=sheet_name, index=False)
                    successful += 1
                else:
                    failed.append(f"{code} ({name})")
                time.sleep(0.5)

            summary = pd.DataFrame({
                'Item': ['Total Companies', 'Success', 'Failures', 'Success Rate', 'Period (Days)', 'Created At'],
                'Value': [
                    total_companies, successful, len(failed),
                    f"{(successful/total_companies*100):.1f}%" if total_companies else "0%",
                    f"Last {period_days} days", datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                ]
            })
            summary.to_excel(writer, sheet_name='Summary', index=False)
            if failed:
                pd.DataFrame({'Failed Companies': failed}).to_excel(writer, sheet_name='Failures', index=False)

    progress(1.0, desc="Excel file creation complete!")
    return excel_filename


def main_scrape_function(url_pattern, offset_input, include_stock, stock_days, progress=gr.Progress()):
    """
    Main scraping logic for Gradio interface.
    """
    try:
        progress(0, desc="Processing parameters...")

        if ',' in offset_input:
            offsets = [int(x.strip()) for x in offset_input.split(',')]
        else:
            max_offset = int(offset_input)
            offsets = list(range(0, max_offset + 1, 30))

        progress(0.1, desc="Starting data scraping...")

        df, scrape_logs = scrape_multiple_pages(url_pattern, offsets, progress)
        if df.empty:
            return None, None, f"Scraping failed — no data retrieved.\n\nDetails:\n{scrape_logs}"

        progress(0.8, desc="Creating Excel file...")

        excel_file = create_styled_excel(df, include_stock, stock_days, progress)
        stats = f"""
✅ Scraping completed successfully!

📊 Summary:
• Total records: {len(df)}
• Index range: {df['Index'].min()} - {df['Index'].max()}
• Company code range: {df['Company Code'].min()} - {df['Company Code'].max()}
• With ESG links: {len(df[df['ESG URL'] != ''])}
• Without ESG links: {len(df[df['ESG URL'] == ''])}

📄 File Info:
• Excel file: {excel_file}
• Includes stock data: {'Yes' if include_stock else 'No'}
• Stock period: {stock_days} days (if applicable)

🔍 Scraping Details:
{scrape_logs}
"""
        progress(1.0, desc="Done!")
        return df, excel_file, stats

    except Exception as e:
        return None, None, f"Execution error: {str(e)}"


def download_file(filename):
    """
    Provide file for download.
    """
    if filename and os.path.exists(filename):
        return filename
    return None


def create_interface():
    """
    Build the Gradio web UI.
    """
    with gr.Blocks(title="Company Data Scraper Tool", theme=gr.themes.Soft()) as app:
        gr.Markdown("""
        # 📈 Company Data Scraper Tool

        This tool allows you to scrape company data from the specified website, optionally fetch stock data, 
        and export everything to a styled Excel file.
        """)

        with gr.Row():
            with gr.Column(scale=2):
                gr.Markdown("### 🔧 Configuration")

                url_input = gr.Textbox(
                    label="URL Pattern",
                    value="https://cgc.twse.com.tw/front/chPage?offset={}&max=30&format=",
                    placeholder="Enter URL pattern with {} placeholder",
                    info="The {} placeholder will be replaced by each offset value"
                )

                offset_input = gr.Textbox(
                    label="Offset Values",
                    value="0,30,60,90,120",
                    placeholder="e.g., 0,30,60,90,120 or just enter max offset like 120",
                    info="You can separate multiple offsets by commas or enter a single maximum value"
                )

                with gr.Row():
                    include_stock = gr.Checkbox(
                        label="Include Stock Data",
                        value=False,
                        info="Check this to fetch stock prices for each company"
                    )

                    stock_days = gr.Slider(
                        minimum=30,
                        maximum=365,
                        value=90,
                        step=1,
                        label="Stock Data Days",
                        info="Number of most recent days of stock data to retrieve"
                    )

                scrape_btn = gr.Button("🚀 Start Scraping", variant="primary", size="lg")

            with gr.Column(scale=1):
                gr.Markdown("### 📋 How to Use")
                gr.Markdown("""
                1. **URL Pattern**: Enter the target site URL with `{}` as offset placeholder  
                2. **Offsets**:  
                   - Use commas: `0,30,60,90,120`  
                   - Or single value: `120` → generates automatically (0,30,60,...120)  
                3. **Stock Data**: Check to include Yahoo Finance stock data  
                4. **Days**: Choose how many past days to fetch  
                5. Click “Start Scraping” and wait for completion  
                """)

        gr.Markdown("### 📊 Results")

        with gr.Row():
            result_info = gr.Textbox(label="Execution Log", lines=15, max_lines=20, interactive=False)
            data_preview = gr.Dataframe(label="Data Preview", interactive=False)

        download_btn = gr.File(label="📁 Download Excel File", interactive=False, visible=False)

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
        ### 📝 Notes
        - The scraper automatically adds a delay between requests to avoid overloading the target site.  
        - Stock data is retrieved from Yahoo Finance and requires an active internet connection.  
        - The generated Excel file includes full formatting.  
        - Please comply with the target website’s terms of service.
        """)

    return app


# Launch the Gradio app
if __name__ == "__main__":
    app = create_interface()
    app.launch(server_name="0.0.0.0", server_port=7860, share=False, debug=True)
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
