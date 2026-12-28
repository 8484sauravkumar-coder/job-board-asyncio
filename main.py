import asyncio

jobs = [
    {"id": 1, "title": "Python Developer", "company": "Google"},
    {"id": 2, "title": "Web Developer", "company": "Microsoft"},
    {"id": 3, "title": "Data Analyst", "company": "Amazon"},
    {"id": 4, "title": "Java Developer", "company": "Infosys"}
]


async def fetch_job(job):
    print(f"Fetching job: {job['title']}")

    await asyncio.sleep(1)

    print(f"Job fetched: {job['title']} at {job['company']}")
    return job


async def fetch_all_jobs():
    print("===== JOB BOARD PLATFORM =====")
    print("Fetching all jobs asynchronously...\n")

    results = await asyncio.gather(
        *(fetch_job(job) for job in jobs)
    )

    print("\nAll jobs fetched successfully!")

    print("\nAvailable Jobs:")
    for job in results:
        print(f"{job['id']}. {job['title']} - {job['company']}")


asyncio.run(fetch_all_jobs())