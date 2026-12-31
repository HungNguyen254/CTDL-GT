"""Phần 1 (AI-0): lịch khám trong ngày có Hoàn tác và Làm lại."""
from ctdl import LinkedStack


class LichKham:
    def __init__(self):
        self.ds_lich = []              # mã bệnh nhân theo thứ tự lượt khám
        self._lich_su = LinkedStack()  # thao tác đã làm, gần nhất ở đỉnh
        self._lam_lai = LinkedStack()  # thao tác vừa hoàn tác, chờ làm lại

    def dat_lich(self, ma_bn):
        """Thêm ma_bn vào cuối danh sách, ghi ("dat", ma_bn).
        Đã có trong danh sách thì báo ValueError("Bệnh nhân đã có lịch khám"), không ghi gì."""
        # HOAN_THIEN
        patience_code = ma_bn.strip().lower()
        for i in self.ds_lich:
            if i.strip().lower() == patience_code:
                raise ValueError('Bệnh nhân đã có lịch khám')
        self.ds_lich.append(patience_code)
        return print('Đã đặt lịch thành công')

    def huy_lich(self, ma_bn):
        """Bỏ ma_bn khỏi danh sách, ghi ("huy", ma_bn, vi_tri), trả True. Không có thì trả False."""
        # HOAN_THIEN
        patience_code = ma_bn.strip().lower()
        for i,v in enumerate(self.ds_lich):
            if i.strip().lower() == patience_code:
                self._lich_su('Hủy',patience_code,i)
                self.ds_lich.pop(i)
                return True
        return False

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trước thao tác đó, đẩy thao tác vào _lam_lai, trả mã bệnh nhân.
        Không có thì trả None."""
        # HOAN_THIEN
        pass

    def lam_lai(self):
        """Làm lại thao tác ở đỉnh _lam_lai, ghi lại vào _lich_su, trả mã bệnh nhân. Không có thì trả None."""
        # HOAN_THIEN
        pass
