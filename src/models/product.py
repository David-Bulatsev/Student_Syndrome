from sqlalchemy import Column, String, Boolean, Integer, DateTime, Text, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime
from src.db.database import Base


class CanonicalProduct(Base):
    __tablename__ = "canonical_products"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(200), nullable=False)
    brand = Column(String(100), nullable=True)
    category = Column(String(100), nullable=True)
    volume_ml = Column(Integer, nullable=True)
    weight_g = Column(Integer, nullable=True)
    packaging = Column(String(50), nullable=True)
    flavor = Column(String(100), nullable=True)
    sugar_free = Column(Boolean, nullable=True)
    glin = Column(String(50), nullable=True)  # ГЛИн (Группа Логистической Идентификации)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)


class PriceSnapshot(Base):
    __tablename__ = "price_snapshots"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    canonical_product_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    store_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    ts = Column(DateTime(timezone=True), default=datetime.utcnow)
    source_offer_id = Column(UUID(as_uuid=True), nullable=False)
    # Можно добавить price, discount и другие поля


class MatchLink(Base):
    __tablename__ = "match_links"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    canonical_product_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    source_product_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    explanation = Column(JSONB)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)


class Offer(Base):
    __tablename__ = "offers"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    source_product_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    store_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    ts = Column(DateTime(timezone=True), default=datetime.utcnow)
    labels = Column(JSONB, nullable=True)
    in_stock = Column(Boolean, nullable=True)
    # Можно добавить price, old_price, discount и другие поля