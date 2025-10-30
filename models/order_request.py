from typing import List, Optional


class SPRItem:
    def __init__(
        self,
        POSITION_NR: Optional[str] = None,
        PRODUCT_NR: Optional[str] = None,
        PROD_SERIAL_NR: Optional[str] = None,
        BU_QUANTITY: Optional[str] = None
    ):
        self.POSITION_NR = POSITION_NR
        self.PRODUCT_NR = PRODUCT_NR
        self.PROD_SERIAL_NR = PROD_SERIAL_NR
        self.BU_QUANTITY = BU_QUANTITY


class SPRHeader:
    def __init__(
        self,
        FIRM_NR: Optional[str] = None,
        CUSTOMER_NR: Optional[str] = None,
        C_ORDER_NR: Optional[str] = None,
        DATE_SHIPPING: Optional[str] = None,
        WH_NR: Optional[str] = None,
        SPR_ITEM: Optional[List[SPRItem]] = None
    ):
        self.FIRM_NR = FIRM_NR
        self.CUSTOMER_NR = CUSTOMER_NR
        self.C_ORDER_NR = C_ORDER_NR
        self.DATE_SHIPPING = DATE_SHIPPING
        self.WH_NR = WH_NR
        self.SPR_ITEM = SPR_ITEM or []  # ← POPRAWIONE: było SPR_ITEM (duże litery)


class OrderRequest:
    def __init__(self, SPR_HEADER: Optional[List[SPRHeader]] = None):
        self.SPR_HEADER = SPR_HEADER or []