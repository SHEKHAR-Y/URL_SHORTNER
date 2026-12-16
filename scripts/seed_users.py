import asyncio
import csv
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.ext.asyncio import async_sessionmaker

from app.core.database import engine
from app.models.auth import User
from pwdlib import PasswordHash


CSV_FILE = Path("csv/user.csv")
password_hash = PasswordHash.recommended()

SessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
)


async def seed_users():
    if not CSV_FILE.exists():
        raise FileNotFoundError(f"CSV not found: {CSV_FILE}")

    inserted = 0
    skipped = 0

    async with SessionLocal() as db:
        with CSV_FILE.open("r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            for row in reader:
                email = row["email"].strip().lower()
                password = row["password"]

                existing = await db.execute(
                    select(User).where(User.email == email)
                )

                if existing.scalar_one_or_none():
                    print(f"Skipped: {email}")
                    skipped += 1
                    continue

                user = User(
                    email=email,
                    password=password_hash.hash(password),
                )

                db.add(user)
                inserted += 1
                print(f"Added: {email}")

        await db.commit()

    await engine.dispose()

    print("\nSeeding completed!")
    print(f"Inserted: {inserted}")
    print(f"Skipped: {skipped}")


if __name__ == "__main__":
    asyncio.run(seed_users())
