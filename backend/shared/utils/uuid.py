import time
import uuid

def generate_uuid7() -> uuid.UUID:
    """
    Genera un UUIDv7 basado en marcas de tiempo UNIX (milisegundos)
    y bits aleatorios para mantener compatibilidad con índices B-Tree en PostgreSQL.
    """
    timestamp_ms = int(time.time() * 1000)
    rand_a = uuid.uuid4().int & 0xFFF
    rand_b = uuid.uuid4().int & 0x3FFFFFFFFFFFFFFF
    
    uuid_int = (timestamp_ms << 80) | (0x7 << 76) | (rand_a << 64) | (0x2 << 62) | rand_b
    return uuid.UUID(int=uuid_int)