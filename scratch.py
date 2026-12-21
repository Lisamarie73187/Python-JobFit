from app.services.profile import load_profile
from app.services.retrieval import score_bullet, select_bullets
from app.services.storage import get_connection, get_job

job = get_job(get_connection(), 1)
profile = load_profile()

print("must-haves:", job.must_haves)
print()
for b in select_bullets(job, profile):
    print(score_bullet(b, job.must_haves), b.id, b.tags)
    print("   ", b.text[:90])
