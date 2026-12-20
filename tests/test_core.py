import pytest

from core import add_task, complete_task, list_tasks, remove_task
from storage import load_tasks


def test_add_task(tmp_path):
    task = add_task(tmp_path / "tasks.json", "write")
    assert (task.id, task.title, task.done) == (1, "write", False)
    assert task.created_at


def test_list_all_filter(tmp_path):
    path = tmp_path / "tasks.json"
    add_task(path, "one")
    add_task(path, "two")
    assert [t.title for t in list_tasks(path, "all")] == ["one", "two"]


def test_list_open_filter(tmp_path):
    path = tmp_path / "tasks.json"
    one = add_task(path, "one")
    add_task(path, "two")
    complete_task(path, one.id)
    assert [t.title for t in list_tasks(path, "open")] == ["two"]


def test_list_done_filter(tmp_path):
    path = tmp_path / "tasks.json"
    one = add_task(path, "one")
    add_task(path, "two")
    complete_task(path, one.id)
    assert [t.title for t in list_tasks(path, "done")] == ["one"]


def test_complete_task(tmp_path):
    path = tmp_path / "tasks.json"
    task = add_task(path, "one")
    assert complete_task(path, task.id).done


def test_remove_task(tmp_path):
    path = tmp_path / "tasks.json"
    task = add_task(path, "one")
    remove_task(path, task.id)
    assert list_tasks(path) == []


def test_unknown_id_errors(tmp_path):
    path = tmp_path / "tasks.json"
    with pytest.raises(ValueError, match="Unknown task id: 9"):
        complete_task(path, 9)
    with pytest.raises(ValueError, match="Unknown task id: 9"):
        remove_task(path, 9)


def test_ids_not_reused_after_deletion(tmp_path):
    path = tmp_path / "tasks.json"
    first = add_task(path, "one")
    second = add_task(path, "two")
    remove_task(path, second.id)
    third = add_task(path, "three")
    assert third.id > second.id > first.id


def test_corrupt_file_starts_empty(tmp_path):
    path = tmp_path / "tasks.json"
    path.write_text("{")
    assert load_tasks(path) == []
    assert add_task(path, "recovered").id == 1
