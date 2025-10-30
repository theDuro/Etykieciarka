from typing import Optional


class OrderResponseOK:
    def __init__(
        self,
        C_ORDER_NR: Optional[str] = None,
        status: str = "OK",
        sscc: Optional[str] = None,
        ts: Optional[str] = None
    ):
        self.C_ORDER_NR = C_ORDER_NR
        self.status = status
        self.sscc = sscc
        self.ts = ts


class OrderResponseError:
    def __init__(
        self,
        C_ORDER_NR: Optional[str] = None,
        status: str = "ERR",
        error: Optional[str] = None,
        message: Optional[str] = None,
        ts: Optional[str] = None
    ):
        self.C_ORDER_NR = C_ORDER_NR
        self.status = status
        self.error = error
        self.message = message
        self.ts = ts