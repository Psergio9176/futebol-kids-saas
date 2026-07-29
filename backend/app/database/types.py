import uuid
from sqlalchemy import String, TypeDecorator


class UUIDType(TypeDecorator):
    impl = String(36)
    cache_ok = True

    def process_bind_param(self, value, dialect):
        if value is not None:
            return str(value)
        return value

    def process_result_value(self, value, dialect):
        if value is not None:
            return uuid.UUID(value)
        return value

    def load_dialect_impl(self, dialect):
        return dialect.type_descriptor(String(36))
