from app.services.profile import load_profile
from app.services.storage import get_connection, get_job
from app.services.tailor import tailor_bullets

job = get_job(get_connection(), 1)
bullets = load_profile().roles[0].bullets[:3]

result = tailor_bullets(job, bullets)
for s in result.suggestions:
    print(s.source_id)
    print("  was:", s.original)
    print("  now:", s.suggested)
    print("  why:", s.reason)
    print()
