"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def _do_ms(stmt, bien):
    """Thời gian (ms) chạy stmt đúng 1 lần. bien đã dựng sẵn từ trước nên không nằm trong giờ đo."""
    return round(timeit.timeit(stmt, globals={"bien": bien}, number=1) * 1000, 1)


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    ket_qua = []
    for n in cac_n:
        ds = list(range(n))
        q = LinkedQueue()
        for x in range(n):
            q.enqueue(x)
        dq = deque(range(n))
        ket_qua.append((n,
                        _do_ms("while bien: bien.pop(0)", ds),
                        _do_ms("while not bien.is_empty(): bien.dequeue()", q),
                        _do_ms("while bien: bien.popleft()", dq)))
    return ket_qua