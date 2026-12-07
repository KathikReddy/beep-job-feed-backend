
import json
import re

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai"
}

def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip().lower()
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None

def is_fresher(job):
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    seen, out = set(), []
    for j in jobs:
        k = (
            j["company"].strip().lower(),
            j["title"].strip().lower(),
            normalize_city(j["city"]).lower()
        )
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(jobs) if is_fresher(j)
    ]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    results = []

    for job in dedupe(jobs):
        if fresher_only and not is_fresher(job):
            continue

        job_city = normalize_city(job["city"])

        if city and job_city != normalize_city(city):
            continue

        if role_contains and role_contains.strip().lower() not in job["title"].lower():
            continue

        results.append(dict(job, city=job_city))

    return sorted(
        results,
        key=lambda job: job.get("posted_on", ""),
        reverse=True
    )
