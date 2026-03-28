import pandas as pd
from scrapers.internshala_scraper import InternshalaScraper
from scrapers.remoteok_scraper import RemoteOKScraper
from scrapers.remotive_scraper import RemotiveScraper
from scrapers.hn_scraper import HNScraper

from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment, PatternFill

from difflib import get_close_matches


def filter_jobs(jobs, keyword):
    filtered = []
    keyword = keyword.lower()

    for job in jobs:
        title = job["title"].lower()

        if keyword in title:
            filtered.append(job)
            continue

        keyword_parts = keyword.split()

        for part in keyword_parts:
            if part in title:
                filtered.append(job)
                break
            else:
                words = title.split()
                matches = get_close_matches(part, words, n=1, cutoff=0.6)

                if matches:
                    filtered.append(job)
                    break

    return filtered


def remove_duplicates(jobs):
    unique = []
    seen = set()

    for job in jobs:
        key = (job["title"].lower(), job["company"].lower())

        if key not in seen:
            seen.add(key)
            unique.append(job)

    return unique


def rank_jobs(jobs, keyword):
    keyword = keyword.lower()

    for job in jobs:
        score = 0
        title = job["title"].lower()

        if keyword in title:
            score += 50

        if "₹" in str(job.get("stipend", "")):
            score += 20

        if "remote" in job.get("location", "").lower():
            score += 10

        job["score"] = score

    return sorted(jobs, key=lambda x: x["score"], reverse=True)


# 🎨 STYLING FUNCTION
def style_excel(file_path):
    wb = load_workbook(file_path)
    ws = wb.active

    # 🎨 HEADER STYLE
    header_font = Font(bold=True, color="000000")
    header_fill = PatternFill(start_color="FFD700", end_color="FFD700", fill_type="solid")
    alignment = Alignment(horizontal="center")

    for cell in ws[1]:
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = alignment

    # 📏 AUTO WIDTH
    for column in ws.columns:
        max_length = 0
        col_letter = column[0].column_letter

        for cell in column:
            if cell.value:
                max_length = max(max_length, len(str(cell.value)))

        ws.column_dimensions[col_letter].width = max_length + 3

    # ❄️ FREEZE TOP ROW
    ws.freeze_panes = "A2"

    # 🎯 HIGHLIGHTING
    for row in ws.iter_rows(min_row=2):
        stipend_cell = row[3]
        location_cell = row[2]
        score_cell = row[-1]

        # 💰 Stipend highlight
        if stipend_cell.value and "₹" in str(stipend_cell.value):
            stipend_cell.fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")

        # 🌍 Remote highlight
        if location_cell.value and "remote" in str(location_cell.value).lower():
            location_cell.fill = PatternFill(start_color="ADD8E6", end_color="ADD8E6", fill_type="solid")

        # ⭐ Top jobs highlight
        if score_cell.value and score_cell.value >= 60:
            for cell in row:
                cell.fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")

    wb.save(file_path)


def main():
    scrapers = [
        InternshalaScraper(),
        RemoteOKScraper(),
        RemotiveScraper(),
        HNScraper()
    ]

    all_jobs = []

    for scraper in scrapers:
        jobs = scraper.run()
        print(f"{scraper.__class__.__name__} jobs:", len(jobs))
        all_jobs.extend(jobs)

    print("Total jobs scraped:", len(all_jobs))

    keyword = input("Enter role: ")

    filtered = filter_jobs(all_jobs, keyword)
    unique = remove_duplicates(filtered)
    ranked = rank_jobs(unique, keyword)

    print("Final jobs:", len(ranked))

    if len(ranked) == 0:
        print("❌ No jobs found")
        return

    df = pd.DataFrame(ranked)

    file_path = "data/internships.xlsx"
    df.to_excel(file_path, index=False)

    # 🎨 Apply styling
    style_excel(file_path)

    print("✅ Styled Excel ready!")


if __name__ == "__main__":
    main()