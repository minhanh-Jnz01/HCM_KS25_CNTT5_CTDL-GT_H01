"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()

    q.enqueue("M01")
    q.enqueue("M02")
    q.enqueue("M03")

    assert q.roi_hang("M03") == True

    q.enqueue("M04")

    assert q.to_list() == ["M01", "M02", "M04"]
    assert q.size() == 3

    assert q.dequeue() == "M01"
    assert q.to_list() == ["M02", "M04"]


def test_roi_may_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()

    q.enqueue("M01")
    q.enqueue("M02")

    assert q.roi_hang("M01") == True

    assert q.to_list() == ["M02"]
    assert q.size() == 1

    assert q.dequeue() == "M02"
    assert q.to_list() == []
    assert q.is_empty() == True
