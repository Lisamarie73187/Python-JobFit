from app.models import JobPost, SalaryRange
from app.services.storage import get_job, list_jobs, save_job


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
