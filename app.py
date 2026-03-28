import streamlit as st
import pandas as pd

from scrapers.internshala_scraper import InternshalaScraper
from scrapers.remoteok_scraper import RemoteOKScraper
from scrapers.remotive_scraper import RemotiveScraper
from scrapers.hn_scraper import HNScraper

from difflib import get_close_matches


def filter_jobs(jobs, keyword):
    filtered = []
    keyword = keyword.lower()

    for job in jobs:
        title = job["title"].lower()

        if keyword in title:
            filtered.append(job)
            continue

        for part in keyword.split():
            if part in title:
                filtered.append(job)
                break
            else:
                words = title.split()
                if get_close_matches(part, words, n=1, cutoff=0.6):
                    filtered.append(job)
                    break

    return filtered


def remove_duplicates(jobs):
    seen = set()
    unique = []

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

        if keyword in job["title"].lower():
            score += 50

        if "₹" in str(job.get("stipend", "")):
            score += 20

        if "remote" in job.get("location", "").lower():
            score += 10

        job["score"] = score

    return sorted(jobs, key=lambda x: x["score"], reverse=True)


st.title("🚀 AI Internship Finder")

keyword = st.text_input("Enter role (python, ai, full stack):")

if st.button("Search Internships"):

    scrapers = [
        InternshalaScraper(),
        RemoteOKScraper(),
        RemotiveScraper(),
        HNScraper()
    ]

    all_jobs = []

    with st.spinner("Fetching internships..."):
        for scraper in scrapers:
            all_jobs.extend(scraper.run())

    filtered = filter_jobs(all_jobs, keyword)
    unique = remove_duplicates(filtered)
    ranked = rank_jobs(unique, keyword)

    st.success(f"Found {len(ranked)} internships")

    if ranked:
        df = pd.DataFrame(ranked)

        # 🔥 CLICKABLE LINKS
        df["Apply"] = df["link"].apply(lambda x: f"[Apply Here]({x})")

        st.write(df.drop(columns=["link"]).to_markdown(index=False), unsafe_allow_html=True)

        st.subheader("⭐ Top 5 Recommendations")
        st.write(df.head(5).drop(columns=["link"]).to_markdown(index=False), unsafe_allow_html=True)

    else:
        st.warning("No results found")