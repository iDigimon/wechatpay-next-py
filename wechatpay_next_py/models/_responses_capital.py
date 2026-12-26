"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Optional

from . import Response


class BankPageLinks(Response):
    """BankPageLinks 响应字段.

    Attributes:
        next: 下一页的分页链接。可省略，最多 2048 个字符。
        prev: 上一页的分页链接。可省略，最多 2048 个字符。
        self: 当前页的分页链接。可省略，最多 2048 个字符。
    """

    next: Optional[str] = None
    prev: Optional[str] = None
    self: Optional[str] = None


class BankInfo(Response):
    """BankInfo 响应字段.

    Attributes:
        bank_alias: 用于前端展示的银行别名。必返，最多 128 个字符。
        bank_alias_code: 微信支付分配的银行别名编码。必返。
        account_bank: 结算或提现使用的开户银行名称。必返，最多 128 个字符。
        account_bank_code: 开户银行的业务编码。必返。
        need_bank_branch: 为 true 时，请按银行别名编码和城市编码查询支行。必返。
    """

    bank_alias: str
    bank_alias_code: str
    account_bank: str
    account_bank_code: int
    need_bank_branch: bool


class BankBranch(Response):
    """BankBranch 响应字段.

    Attributes:
        bank_branch_name: 开户支行全称。必返，最多 128 个字符。
        bank_branch_id: 开户支行的联行号。必返，最多 64 个字符。
    """

    bank_branch_name: str
    bank_branch_id: str


class BankList(Response):
    """BankList 响应字段.

    Attributes:
        total_count: 符合查询条件的记录总数。必返。
        count: 当前页实际返回的记录数。必返。
        offset: 分页起始偏移量，从 0 开始。必返。
        links: 当前页及相邻页面的分页链接。必返。
        data: 当前页的业务记录列表。可省略。
    """

    total_count: int
    count: int
    offset: int
    links: BankPageLinks
    data: Optional[list[BankInfo]] = None


class BankBranchList(Response):
    """BankBranchList 响应字段.

    Attributes:
        total_count: 符合查询条件的记录总数。必返。
        count: 当前页实际返回的记录数。必返。
        offset: 分页起始偏移量，从 0 开始。必返。
        links: 当前页及相邻页面的分页链接。必返。
        bank_alias: 用于前端展示的银行别名。必返，最多 128 个字符。
        bank_alias_code: 微信支付分配的银行别名编码。必返。
        account_bank: 结算或提现使用的开户银行名称。必返，最多 128 个字符。
        account_bank_code: 开户银行的业务编码。必返。
        data: 当前页的业务记录列表。可省略。
    """

    total_count: int
    count: int
    offset: int
    links: BankPageLinks
    bank_alias: str
    bank_alias_code: str
    account_bank: str
    account_bank_code: int
    data: Optional[list[BankBranch]] = None


for _model in (
    BankPageLinks,
    BankInfo,
    BankBranch,
    BankList,
    BankBranchList,
):
    _model.__module__ = f"{__package__}.responses"
