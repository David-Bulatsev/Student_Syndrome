from sqlalchemy import Column, String, Boolean, Integer, DateTime, Text
from sqlalchemy.dialects.postgresql import UUID, JSONB
import uuid
from datetime import datetime
from src.db.database import Base


class Store(Base):
    __tablename__ = "stores"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    code = Column(String(50), nullable=False, unique=True, index=True)  # '5ka','dkde','magnit'
    name = Column(String(100), nullable=False)
    region_code = Column(String(10), nullable=False)
    url = Column(String, nullable=True)
    active = Column(Boolean, default=True)


class SourceProduct(Base):
    __tablename__ = "source_products"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    store_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    external_id = Column(String, nullable=False)
    raw_title = Column(Text, nullable=False)
    brand_raw = Column(String, nullable=True)
    size_raw = Column(String, nullable=True)
    category_raw = Column(String, nullable=True)
    url = Column(String, nullable=True)
    payload = Column(JSONB)  # PostgreSQL JSONB
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)


class ScrapeJob(Base):
    __tablename__ = "scrape_jobs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    store_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    started_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    finished_at = Column(DateTime(timezone=True), nullable=True)
    items_total = Column(Integer, default=0)
    items_ok = Column(Integer, default=0)
    items_error = Column(Integer, default=0)
    log = Column(Text, nullable=True)