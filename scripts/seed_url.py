import asyncio
import csv
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.ext.asyncio import async_sessionmaker

from app.core.database import engine
from app.models.auth import User
from app.models.link import URL
from pwdlib import PasswordHash


CSV_FILE = Path("csv/url.csv")
password_hash = PasswordHash.recommended()

SessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
)


async def seed_url():
    if not CSV_FILE.exists():
        raise FileNotFoundError(f"CSV not found: {CSV_FILE}")

    inserted = 0
    skipped = 0

    async with SessionLocal() as db:
        # login with existing user
        with CSV_FILE.open("r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            for row in reader:
                url = row["url"].strip().lower()

                existing = await db.execute(
                    select(URL).where(URL.original == url)
                )

                if existing.scalar_one_or_none():
                    print(f"Skipped: {url}")
                    skipped += 1
                    continue

                url = URL(
                    user_id="aad105c9-dbc0-4f5c-ba0b-ccfccd5f1e89", # hardcoding for now only for testing
                    original=url
                )

                db.add(url)
                inserted += 1
                print(f"Added: {url}")

        await db.commit()

    await engine.dispose()

    print("\nSeeding completed!")
    print(f"Inserted: {inserted}")
    print(f"Skipped: {skipped}")


if __name__ == "__main__":
    asyncio.run(seed_url())
