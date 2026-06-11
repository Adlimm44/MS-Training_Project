#!/bin/bash

echo "Waiting for database to be ready..."
sleep 10

echo "Seeding database..."
python -c "
from faker import Faker
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.auth.model import User, RoleEnum
from app.employee.model import LeaveRequest, LeaveTypeEnum, LeaveStatusEnum
from app.auth.db import Base, sync_engine
from app.auth.utils import hash_password
import random
from datetime import date, timedelta

fake = Faker()

Base.metadata.create_all(sync_engine)
SessionLocal = sessionmaker(bind=sync_engine)
db = SessionLocal()

roles = [RoleEnum.employee, RoleEnum.manager, RoleEnum.hr]
departments = ['Engineering', 'HR', 'Finance', 'Operations', 'Sales']

users = []
for i in range(20):
    user = User(
        full_name=fake.name(),
        email=fake.unique.email(),
        hashed_password=hash_password('password123'),
        role=random.choice(roles),
        department=random.choice(departments)
    )
    db.add(user)
    users.append(user)

db.commit()

leave_types = [LeaveTypeEnum.annual, LeaveTypeEnum.medical, LeaveTypeEnum.emergency]
statuses = [LeaveStatusEnum.pending, LeaveStatusEnum.approved, LeaveStatusEnum.rejected]

for user in users:
    for _ in range(3):
        start = date.today() - timedelta(days=random.randint(1, 60))
        end = start + timedelta(days=random.randint(1, 5))
        leave = LeaveRequest(
            user_id=user.id,
            leave_type=random.choice(leave_types),
            start_date=start,
            end_date=end,
            reason=fake.sentence(),
            status=random.choice(statuses),
            manager_comment=fake.sentence() if random.random() > 0.5 else None
        )
        db.add(leave)

db.commit()
db.close()
print('Seeding complete!')
"