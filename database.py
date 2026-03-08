from supabase import create_client

url = "https://vioswutkchdhdyjiskga.supabase.co"
key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InZpb3N3dXRrY2hkaGR5amlza2dhIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzI5MTgwMjksImV4cCI6MjA4ODQ5NDAyOX0.lo2Wc6t7JUU8Rv71urmLr2sqp6SVw8UySCBB5D2AjKI"

supabase = create_client(url, key)