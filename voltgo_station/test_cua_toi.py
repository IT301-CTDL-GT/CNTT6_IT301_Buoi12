import pytest

from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_mot_phan_tu():
    queue = LinkedQueue()
    assert queue.is_empty() is True
    assert queue.size() == 0
    assert queue.to_list() == []
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        queue.peek()

    queue.enqueue("A")
    assert queue.peek() == "A"
    assert queue.size() == 1
    assert queue.dequeue() == "A"
    assert queue.is_empty() is True
    assert queue.tail is None


def test_queue_lay_hết_rồi_them_lai():
    queue = LinkedQueue()
    for value in ("A", "B", "C"):
        queue.enqueue(value)

    assert [queue.dequeue(), queue.dequeue(), queue.dequeue()] == ["A", "B", "C"]
    assert queue.is_empty() is True

    queue.enqueue("D")
    assert queue.to_list() == ["D"]
    assert queue.dequeue() == "D"
    assert queue.is_empty() is True


def test_queue_roi_phan_tu_dau_cuoi_va_khong_tim_thay():
    queue = LinkedQueue()
    for value in ("A", "B", "C"):
        queue.enqueue(value)

    assert queue.roi_hang("A") is True
    assert queue.to_list() == ["B", "C"]

    assert queue.roi_hang("C") is True
    assert queue.to_list() == ["B"]
    assert queue.roi_hang("khong_co") is False
    assert queue.to_list() == ["B"]


def test_stack_rong_mot_phan_tu_va_lay_luot_tu_cuoi():
    stack = LinkedStack()
    assert stack.is_empty() is True
    assert stack.size() == 0
    with pytest.raises(IndexError, match="Ngăn xếp rỗng"):
        stack.pop()
    with pytest.raises(IndexError, match="Ngăn xếp rỗng"):
        stack.peek()

    stack.push("mot")
    assert stack.peek() == "mot"
    assert stack.size() == 1
    assert stack.pop() == "mot"
    assert stack.is_empty() is True


def test_lich_huy_o_dau_cuoi_va_trung_bien_so():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")

    assert lich.huy_lich("51K-111.11") is True
    assert lich.ds_lich == ["51K-222.22"]
    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == []
    assert lich.huy_lich("51K-333.33") is False

    lich.dat_lich("51K-222.22")
    with pytest.raises(ValueError, match="Xe đã có lịch sạc"):
        lich.dat_lich("51K-222.22")


def test_lich_hoan_tac_huy_va_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.huy_lich("51K-111.11")

    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]
    assert lich.lam_lai() == "51K-111.11"
    assert lich.ds_lich == ["51K-222.22"]


def test_thao_tac_moi_sau_hoan_tac_phai_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.hoan_tac()

    lich.dat_lich("51K-333.33")
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.lam_lai() is None
        