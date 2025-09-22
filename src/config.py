import os
from dotenv import load_dotenv
from supabase import create_client, Client

load_dotenv()  # loads .env from project root


class SupabaseConfig:
    """Singleton-style access to Supabase client."""

    _client: Client | None = None

    @classmethod
    def get_client(cls) -> Client:
        if cls._client is None:
            url = os.getenv("SUPABASE_URL")
            key = os.getenv("SUPABASE_KEY")
            if not url or not key:
                raise RuntimeError(
                    "SUPABASE_URL and SUPABASE_KEY must be set in environment (.env)"
                )
            cls._client = create_client(url, key)
        return cls._client