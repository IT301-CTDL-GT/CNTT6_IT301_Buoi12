"""Phần 1 (AI-0): lịch sạc trong ngày có Hoàn tác và Làm lại."""
from ctdl import LinkedStack


class LichSac:
    def __init__(self):
        self.ds_lich = []              # biển số theo thứ tự lượt sạc
        self._lich_su = LinkedStack()  # thao tác đã làm, gần nhất ở đỉnh
        self._lam_lai = LinkedStack()  # thao tác vừa hoàn tác, chờ làm lại

    def dat_lich(self, bien_so):
        """Thêm bien_so vào cuối danh sách, ghi ("dat", bien_so).
        Đã có trong danh sách thì báo ValueError("Xe đã có lịch sạc"), không ghi gì."""
        # HOAN_THIEN
        if bien_so in self.ds_lich:
            raise ValueError("Xe đã có lịch sạc")
        
        self.ds_lich.append(bien_so)
        self._lich_su.push(("dat",bien_so))
        self._lam_lai.clear()

        

    def huy_lich(self, bien_so):
        """Bỏ bien_so khỏi danh sách, ghi ("huy", bien_so, vi_tri), trả True. Không có thì trả False."""
        # HOAN_THIEN
        if bien_so not in self.ds_lich:
            return False
        vi_tri = self.ds_lich.index(bien_so)
        self.ds_lich.pop(vi_tri)
        self._lich_su.push(("huy",bien_so,vi_tri))
        self._lam_lai.clear()
        return True
        

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trước thao tác đó, đẩy thao tác vào _lam_lai, trả biển số.
        Không có thì trả None."""
        # HOAN_THIEN
        if self._lich_su.is_empty():
            return None

        target = self._lich_su.pop()

        if target[0] == "dat":
            self.ds_lich.pop()
            
        elif target[0] == "huy":
            self.ds_lich.insert(target[2],target[1])

        self._lam_lai.push(target)
        return target[1]

    def lam_lai(self):
        """Làm lại thao tác ở đỉnh _lam_lai, ghi lại vào _lich_su, trả biển số. Không có thì trả None."""
        # HOAN_THIEN
        if self._lam_lai.is_empty():
            return None

        target = self._lam_lai.pop()

        if target[0] == "dat":
            self.ds_lich.append(target[1])
        elif target[0] == "huy":
            self.ds_lich.pop(target[2])

        self._lich_su.push(target)
        return target[1]
