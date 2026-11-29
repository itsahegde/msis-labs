
import re
import time
import pandas as pd
from datetime import timedelta
from jobspy import scrape_jobs

# =====================================================
# CONFIGURATION
# =====================================================

SITES = [
    "linkedin",
    "indeed",
    "glassdoor",
    "zip_recruiter",
    "google",
    "bayt",
    "naukri",
    "bdjobs",
    "hellowork",
]

SEARCH_TERMS = [
    "fresher data analyst",
    "entry level data analyst",
    "junior data analyst",
    "data science intern",
    "fresher data scientist",
    "junior data engineer",
    "data analytics trainee",
    "business intelligence analyst fresher",
    "SQL analyst fresher",
    "Python data analyst",
    "machine learning intern",
]

LOCATIONS = [
    {
        "location": "Bangalore, Karnataka, India",
        "remote": False,
    },
    {
        "location": "India",
        "remote": True,
    },
]

HOURS_OLD = 24
RESULTS_PER_SITE = 25
OUTPUT_FILE = "fresher_data_jobs.csv"

# =====================================================
# FILTER PATTERNS
# =====================================================

DATA_ROLE_PATTERN = re.compile(
    r"data analyst|data scientist|data engineer|"
    r"data analytics|business intelligence|bi analyst|"
    r"sql analyst|analytics engineer|"
    r"machine learning|ml intern|"
    r"data science|reporting analyst",
    re.I,
)

ENTRY_PATTERN = re.compile(
    r"fresher|fresh graduate|graduate|entry.level|"
    r"junior|trainee|intern|internship|"
    r"0\s*[-–to]+\s*2\s*years?|"
    r"no experience|early career|associate",
    re.I,
)

SENIOR_PATTERN = re.compile(
    r"\b(senior|sr\.?|lead|principal|manager|director|"
    r"staff|architect|head of)\b",
    re.I,
)

# =====================================================
# RELEVANCE CHECK
# =====================================================

def is_relevant(row):

    title = str(row.get("title", ""))
    description = str(row.get("description", ""))

    if not DATA_ROLE_PATTERN.search(title):
        return False

    if SENIOR_PATTERN.search(title):
        return False

    if ENTRY_PATTERN.search(title):
        return True

    if ENTRY_PATTERN.search(description):
        return True

    return False


# =====================================================
# SCRAPE JOBS
# =====================================================

def fetch_jobs():

    all_jobs = []

    for target in LOCATIONS:

        location = target["location"]
        remote = target["remote"]

        print(f"\nSearching location: {location}")
        print(f"Remote: {remote}")

        for term in SEARCH_TERMS:

            print(f"\nKeyword: {term}")

            try:

                # Search non-Google job boards
                normal_sites = [
                    site for site in SITES
                    if site != "google"
                ]

                jobs = scrape_jobs(
                    site_name=normal_sites,
                    search_term=term,
                    location=location,
                    is_remote=remote,
                    results_wanted=RESULTS_PER_SITE,
                    hours_old=HOURS_OLD,
                    country_indeed="India",
                    verbose=0,
                )

                if not jobs.empty:
                    jobs["search_location"] = location
                    jobs["search_remote"] = remote
                    all_jobs.append(jobs)

                # Search Google Jobs separately
                google_jobs = scrape_jobs(
                    site_name=["google"],
                    google_search_term=term,
                    location=location,
                    is_remote=remote,
                    results_wanted=RESULTS_PER_SITE,
                    hours_old=HOURS_OLD,
                    country_indeed="India",
                    verbose=0,
                )

                if not google_jobs.empty:
                    google_jobs["search_location"] = location
                    google_jobs["search_remote"] = remote
                    all_jobs.append(google_jobs)

            except Exception as error:
                print(f"Search failed for {term}: {error}")

            time.sleep(1)

    if not all_jobs:
        return pd.DataFrame()

    return pd.concat(all_jobs, ignore_index=True)


# =====================================================
# CLEAN AND FILTER RESULTS
# =====================================================

def clean_jobs(jobs):

    if jobs.empty:
        return jobs

    # Remove duplicate application URLs
    if "job_url" in jobs.columns:
        jobs = jobs.drop_duplicates(
            subset=["job_url"],
            keep="first",
        )

    # Keep relevant data roles
    jobs = jobs[
        jobs.apply(is_relevant, axis=1)
    ].copy()

    if jobs.empty:
        return jobs

    # Ensure date column exists
    if "date_posted" not in jobs.columns:
        jobs["date_posted"] = pd.NaT

    # Identify records with a time component
    raw_dates = jobs["date_posted"].astype(str)

    has_time = raw_dates.str.contains(
        r"\d{1,2}:\d{2}|T\d{2}",
        regex=True,
        na=False,
    )

    # Convert dates to UTC
    jobs["date_posted"] = pd.to_datetime(
        jobs["date_posted"],
        errors="coerce",
        utc=True,
    )

    cutoff = (
        pd.Timestamp.now(tz="UTC")
        - pd.Timedelta(hours=24)
    )

    # Keep exact recent timestamps.
    # Retain date-only records because they lack
    # sufficient precision for exact 24-hour filtering.
    valid_date = (
        jobs["date_posted"].notna()
        & (
            ~has_time
            | (jobs["date_posted"] >= cutoff)
        )
    )

    jobs = jobs[valid_date].copy()

    if jobs.empty:
        return jobs

    # =================================================
    # SALARY FORMATTING
    # =================================================

    def format_salary(row):

        minimum = row.get("min_amount")
        maximum = row.get("max_amount")
        currency = row.get("currency")

        if pd.notna(minimum) and pd.notna(maximum):
            return f"{currency} {minimum} - {maximum}"

        if pd.notna(minimum):
            return f"{currency} {minimum}"

        if pd.notna(maximum):
            return f"{currency} {maximum}"

        return "Not disclosed"

    jobs["salary"] = jobs.apply(
        format_salary,
        axis=1,
    )

    # =================================================
    # SELECT RELEVANT COLUMNS
    # =================================================

    columns = [
        "title",
        "company",
        "location",
        "date_posted",
        "job_type",
        "salary",
        "site",
        "job_url",
    ]

    for column in columns:
        if column not in jobs.columns:
            jobs[column] = None

    jobs = jobs[columns]

    # Sort newest first
    jobs = jobs.sort_values(
        by="date_posted",
        ascending=False,
    )

    return jobs.reset_index(drop=True)


# =====================================================
# MAIN
# =====================================================

def main():

    print("=" * 60)
    print("FRESHER DATA JOB SEARCH")
    print("Bangalore + Remote India")
    print("Last 24 hours")
    print("=" * 60)

    raw_jobs = fetch_jobs()

    print(f"\nTotal jobs collected: {len(raw_jobs)}")

    final_jobs = clean_jobs(raw_jobs)

    print(f"Relevant jobs found: {len(final_jobs)}")

    if final_jobs.empty:

        print("\nNo matching jobs found.")
        return

    # Export CSV
    final_jobs.to_csv(
        OUTPUT_FILE,
        index=False,
        encoding="utf-8-sig",
    )

    print("\n" + "=" * 60)
    print("RELEVANT JOB LISTINGS")
    print("=" * 60)

    for index, job in final_jobs.iterrows():

        print(f"\n{index + 1}. {job['title']}")
        print(f"Company: {job['company']}")
        print(f"Location: {job['location']}")
        print(f"Posted: {job['date_posted']}")
        print(f"Job type: {job['job_type']}")
        print(f"Salary: {job['salary']}")
        print(f"Source: {job['site']}")
        print(f"Apply: {job['job_url']}")

    print("\n" + "=" * 60)
    print(f"CSV saved: {OUTPUT_FILE}")
    print("=" * 60)


if __name__ == "__main__":
    main()
