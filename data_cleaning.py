import pandas as pd, numpy as np, random
from faker import Faker
fake = Faker("en_IN")
random.seed(42); np.random.seed(42)

jobs = ["Data Analyst","Python Developer","HR Executive","Sales Associate","Support Engineer","Marketing Intern"]
sources = ["LinkedIn","Naukri","Referral","Company Website","Campus","Indeed"]

rows = []
for i in range(2000):
    applied = fake.date_between(start_date="-12M", end_date="-1M")
    stage = np.random.choice(["Rejected","Screened","Interviewed","Offered","Hired"], p=[.40,.25,.18,.07,.10])
    days = int(np.random.normal(24, 8)) if stage in ["Offered","Hired"] else None
    rows.append({
        "candidate_id": i+1, "name": fake.name(),
        "job_title": random.choice(jobs), "source": random.choice(sources),
        "applied_date": applied, "ai_score": int(np.clip(np.random.normal(62, 15), 10, 99)),
        "final_stage": stage,
        "hired_date": (pd.Timestamp(applied) + pd.Timedelta(days=days)) if stage == "Hired" else None,
        "offer_accepted": (np.random.rand() < .75) if stage in ["Offered","Hired"] else None
    })
pd.DataFrame(rows).to_csv("data/applicants_raw.csv", index=False)