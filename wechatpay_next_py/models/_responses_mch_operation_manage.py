"""Generated business models. Edit spec/models.json to regenerate."""

from typing import Optional

from . import Response


class SubMerchantRecoverySpecification(Response):
    """SubMerchantRecoverySpecification 响应字段.

    Attributes:
        limitation_case_id: 管控单据号，可与管控流水通知中的 business_code 关联。可省略。
        limitation_reason_type: 商户功能受限的原因类别。可省略。
        limitation_reason: 商户功能受限的具体原因。可省略，最多 512 个字符。
        limitation_reason_describe: 对受限原因的补充说明。可省略。
        relate_limitations: 同时受影响的功能列表。可省略。
        other_relate_limitations: 其他关联限制的说明。可省略。
        recover_way: 解除限制的处理方式。可省略。
        recover_way_param: 含义取决于解脱路径，可能包含多条以英文逗号分隔的记录单号。可省略，最多 1024 个字符。
        recover_help_url: 帮助商户恢复功能的指引链接。可省略，最多 1024 个字符。
        limitation_action_type: 平台采取的限制措施类型。可省略。
        limitation_start_date: 延迟管控的预计开始时间，不能据此判断已生效。可省略。
        limitation_date: 实际管控时间，延迟管控未生效时不返回。可省略。
    """

    limitation_case_id: Optional[str] = None
    limitation_reason_type: Optional[str] = None
    limitation_reason: Optional[str] = None
    limitation_reason_describe: Optional[str] = None
    relate_limitations: Optional[list[str]] = None
    other_relate_limitations: Optional[str] = None
    recover_way: Optional[str] = None
    recover_way_param: Optional[str] = None
    recover_help_url: Optional[str] = None
    limitation_action_type: Optional[str] = None
    limitation_start_date: Optional[str] = None
    limitation_date: Optional[str] = None


class SubMerchantLimitations(Response):
    """SubMerchantLimitations 响应字段.

    Attributes:
        mchid: 返回的子商户号，应与请求参数 sub_mchid 一致。必返。
        limited_functions: 当前受限能力。可能包含新增能力值。可省略。
        other_limited_functions: 其他受限功能的说明。可省略。
        recovery_specifications: 各条管控原因及对应的解脱路径。可省略。
    """

    mchid: str
    limited_functions: Optional[list[str]] = None
    other_limited_functions: Optional[str] = None
    recovery_specifications: Optional[list[SubMerchantRecoverySpecification]] = None


for _model in (
    SubMerchantRecoverySpecification,
    SubMerchantLimitations,
):
    _model.__module__ = f"{__package__}.responses"
