import json
import datetime
import happybase

conn = happybase.Connection("localhost", port=9090)
table = conn.table("browsing_sessions")

REVERSE_OFFSET = 9999999999
SAMPLE_SIZE = 5000

with open("sessions_0.json", "r", encoding="utf-8") as f:
    sessions = json.load(f)[:SAMPLE_SIZE]

with table.batch(batch_size=500) as batch:
    for s in sessions:
        ts = datetime.datetime.fromisoformat(s["start_time"]).timestamp()
        reverse_ts = int(REVERSE_OFFSET - ts)
        row_key = f"{s['user_id']}_{reverse_ts}"

        batch.put(row_key, {
            b"details:session_id": s["session_id"].encode(),
            b"details:start_time": s["start_time"].encode(),
            b"details:duration_seconds": str(s["duration_seconds"]).encode(),
            b"details:device": s["device_profile"]["type"].encode(),
            b"details:browser": s["device_profile"]["browser"].encode(),
            b"engagement:products_viewed_count": str(len(s["viewed_products"])).encode(),
            b"engagement:converted": ("yes" if s["conversion_status"] == "converted" else "no").encode(),
        })

print(f"Loaded {len(sessions)} sessions into HBase table browsing_sessions.")

conn.close()