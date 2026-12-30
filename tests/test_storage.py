from app.models import JobPost, SalaryRange
from app.services.storage import count_jobs, get_job, list_jobs, save_job


def make_job(**overrides):
    fields = {"title": "Engineer", "company": "Acme", "raw_text": "the post"}
    return JobPost(**{**fields, **overrides})


def test_save_and_read_back(conn):
    job = make_job(
        remote=True,
        must_haves=["React", "SQL"],
        salary=SalaryRange(min=100, max=200),
    )

    job_id = save_job(conn, job)
    saved = get_job(conn, job_id)

    assert saved is not None
    assert saved.id == job_id
    assert saved.remote is True
    assert saved.must_haves == ["React", "SQL"]
    assert saved.salary == SalaryRange(min=100, max=200)
    assert saved.raw_text == "the post"


def test_job_without_salary_reads_back_with_none(conn):
    saved = get_job(conn, save_job(conn, make_job()))

    assert saved is not None
    assert saved.salary is None


def test_missing_job_is_none(conn):
    assert get_job(conn, 99) is None


def test_list_is_newest_first_and_leaves_out_raw_text(conn):
    first = save_job(conn, make_job(title="First"))
    second = save_job(conn, make_job(title="Second"))

    jobs = list_jobs(conn)

    assert [j.id for j in jobs] == [second, first]
    assert not hasattr(jobs[0], "raw_text")


def test_list_sorts_oldest_first_and_pages(conn):
    ids = [save_job(conn, make_job(title=f"Job {n}")) for n in range(5)]

    assert [j.id for j in list_jobs(conn, sort="oldest")] == ids
    assert [j.id for j in list_jobs(conn, sort="oldest", limit=2, offset=2)] == ids[2:4]
    assert [j.id for j in list_jobs(conn, limit=2)] == ids[::-1][:2]


def test_count_jobs(conn):
    assert count_jobs(conn) == 0
    save_job(conn, make_job())
    save_job(conn, make_job())
    assert count_jobs(conn) == 2


def test_search_matches_title_or_company_case_insensitively(conn):
    react = save_job(conn, make_job(title="React Engineer", company="Acme"))
    quo = save_job(conn, make_job(title="Designer", company="Quo"))
    save_job(conn, make_job(title="Writer", company="Other"))

    assert [j.id for j in list_jobs(conn, search="react")] == [react]
    assert [j.id for j in list_jobs(conn, search=" QUO ")] == [quo]
    assert count_jobs(conn, search="e") == 3
    assert count_jobs(conn, search="nothing") == 0


def test_search_treats_wildcards_as_plain_text(conn):
    save_job(conn, make_job(title="Engineer"))
    percent = save_job(conn, make_job(title="100% remote"))

    assert [j.id for j in list_jobs(conn, search="%")] == [percent]
    assert list_jobs(conn, search="_") == []
