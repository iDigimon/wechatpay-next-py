# Python V3 资源分组调整记录（历史）

以下两套调用路径均已退役。当前版本请参阅[业务实体迁移表](entity-migration.md)。

本表记录 Python SDK 开发期间调整调用路径的 388 个 V3 操作。另有 58 个操作的调用路径保持不变。当前完整目录和请求模型见 [API 索引](../API.md)。

表中路径相对于客户端实例。同步和异步使用相同路径，异步调用需要 `await`。直接搜索原方法即可定位新入口。使用关键字参数传入原来的单号，SDK 会选择对应的 HTTP 请求。

例如，原来的 `client.transactions.get_by_transaction_id(transaction_id=number)` 改为 `client.pay.transactions(transaction_id=number)`。同一资源还提供 `client.pay.transactions.jsapi(...)` 和 `client.pay.transactions.close(...)`。

[普通商户](#普通商户) · [合作伙伴](#合作伙伴)

本次调整不改变请求路径、商户身份、权限或返回模型。V2、x402、前端调起和回调不受影响。原有 `client.download` 下载方法仍可使用，新增资源下的下载方法见 [API 索引](../API.md#下载签名与辅助方法)。

## 普通商户

共 106 个操作，按原入口排序。

| 原入口 | 当前入口 | 操作 |
| --- | --- | --- |
| `bills.fund_flow` | `bill.fund_flow_bill` | 申请资金账单 |
| `bills.profit_sharing` | `profit_sharing.bills` | 申请分账账单，下载链接 30 秒内有效 |
| `bills.trade` | `bill.trade_bill` | 申请交易账单 |
| `business_circle.get_authorization` | `business_circle.user_authorizations` | 查询商圈会员积分服务授权状态 |
| `business_circle.get_points_status` | `business_circle.users.points.commit_status` | 查询商圈会员当日待积分状态 |
| `business_circle.notify_points` | `business_circle.points.notify` | 同步商圈会员积分结果 |
| `business_circle.sync_parking` | `business_circle.parkings` | 同步商圈会员车辆进出场状态 |
| `combine_transaction.app` | `combine_transactions.app` | APP 合单下单 |
| `combine_transaction.h5` | `combine_transactions.h5` | H5 合单下单 |
| `combine_transaction.jsapi` | `combine_transactions.jsapi` | JSAPI 或小程序合单下单 |
| `combine_transaction.native` | `combine_transactions.native` | Native 合单下单 |
| `combine_transactions.get` | `combine_transactions` | 按合单商户订单号查询合单 |
| `complaints.complete` | `merchant_service.complaints_v2.complete` | 反馈投诉处理完成 |
| `complaints.get` | `merchant_service.complaints_v2.get` | 查询投诉单详情 |
| `complaints.history` | `merchant_service.complaints_v2.negotiation_historys` | 查询投诉单协商历史 |
| `complaints.images.download` | `merchant_service.images.download` | 下载投诉图片凭证 |
| `complaints.images.upload` | `merchant_service.images.upload` | 上传投诉反馈图片 |
| `complaints.list` | `merchant_service.complaints_v2.list` | 查询投诉单列表 |
| `complaints.notifications.create` | `merchant_service.complaint_notifications.create` | 创建投诉通知回调地址 |
| `complaints.notifications.delete` | `merchant_service.complaint_notifications.delete` | 删除投诉通知回调地址 |
| `complaints.notifications.get` | `merchant_service.complaint_notifications.get` | 查询投诉通知回调地址 |
| `complaints.notifications.update` | `merchant_service.complaint_notifications.update` | 更新投诉通知回调地址 |
| `complaints.respond` | `merchant_service.complaints_v2.response` | 回复投诉用户 |
| `complaints.respond_immediate` | `merchant_service.complaints_v2.response_immediate_service` | 回复需要即时服务的投诉单 |
| `complaints.update_refund_progress` | `merchant_service.complaints_v2.update_refund_progress` | 更新退款审批结果 |
| `marketing.busi_favor.coupons.get` | `marketing.busi_favor.users.coupons.appids.get` | 按券码与用户身份查询商家券详情 |
| `marketing.busi_favor.coupons.list` | `marketing.busi_favor.users.coupons.list` | 按商户身份、批次及状态查询用户的商家券 |
| `marketing.favor.coupons.get` | `marketing.favor.users.coupons.get` | 查询代金券详情 |
| `marketing.favor.coupons.list` | `marketing.favor.users.coupons.list` | 按创建方或可核销商户查询用户券 |
| `marketing.favor.coupons.send` | `marketing.favor.users.coupons.send` | 发放指定批次代金券，可由授权发券方跨商户发放 |
| `marketing.favor.flows.refund` | `marketing.favor.stocks.refund_flow` | 申请批次退款明细，下载链接 30 秒有效 |
| `marketing.favor.flows.use` | `marketing.favor.stocks.use_flow` | 申请批次核销明细，下载链接 30 秒有效 |
| `marketing.favor.stocks.create` | `marketing.favor.coupon_stocks` | 创建代金券批次 |
| `marketing.media.upload` | `marketing.favor.media.image_upload` | 上传营销图片，返回永久媒体地址 |
| `marketing.member_cards.set_rights` | `marketing.member_card_open.cards.codes.rights` | 更新微信会员卡积分、专享价、发票或专属咨询信息 |
| `marketing.pay_gifts.create` | `marketing.pay_gift_activity.unique_threshold_activity` | 创建支付有礼全场满额送，仅限仍有权限的存量接入 |
| `marketing.pay_gifts.get` | `marketing.pay_gift_activity.activities.get` | 查询存量支付有礼活动详情 |
| `marketing.pay_gifts.goods.list` | `marketing.pay_gift_activity.activities.goods.list` | 查询存量支付有礼活动的指定商品 |
| `marketing.pay_gifts.list` | `marketing.pay_gift_activity.activities.list` | 分页查询存量支付有礼活动，页码从零开始 |
| `marketing.pay_gifts.merchants.add` | `marketing.pay_gift_activity.activities.merchants.add` | 新增存量支付有礼活动的发券商户，须核对失败列表 |
| `marketing.pay_gifts.merchants.list` | `marketing.pay_gift_activity.activities.merchants.list` | 查询存量支付有礼活动的发券商户 |
| `marketing.pay_gifts.merchants.remove` | `marketing.pay_gift_activity.activities.merchants.delete` | 移除存量支付有礼活动的发券商户 |
| `marketing.pay_gifts.terminate` | `marketing.pay_gift_activity.activities.terminate` | 终止存量支付有礼活动，签名正文为空 |
| `medical.orders.create` | `med_ins.orders.create` | 创建医保自费混合订单 |
| `medical.orders.get_by_mix_trade_no` | `med_ins.orders.get` | 按医保自费混合订单号查单 |
| `medical.orders.get_by_out_trade_no` | `med_ins.orders.get` | 按下单方订单号查医保混合单 |
| `medical.refunds.notify` | `med_ins.refunds.notify` | 医保退款成功后主动同步结果 |
| `mobile_plus.contracts.get` | `mobile_plus.contract.query_contract_by_contract_no` | 按微信协议号查约，须核对本地签约记录 |
| `mobile_plus.contracts.get_by_out_contract_no` | `mobile_plus.contract.query_contract_by_out_contract_no` | 按方案和商户签约号查约，须传签约用户 OpenID |
| `mobile_plus.contracts.presign` | `mobile_plus.contract.presign` | 申请高速手机+预签约，仅开放小程序签约 |
| `mobile_plus.contracts.terminate` | `mobile_plus.contract.terminate_contract` | 发起高速手机+解约，解约中须查证，禁止循环重试 |
| `mobile_plus.refunds.create` | `refund.domestic.refunds.mobile_plus.create` | 高速手机免密申请退款 |
| `mobile_plus.refunds.get` | `refund.domestic.refunds.mobile_plus.get` | 高速手机免密按商户退款单号查退款 |
| `papay.notify` | `papay.contracts.notify` | 向用户发送委托代扣预扣费通知，需单独开通权限 |
| `parking.entries.create` | `vehicle.parking.parkings.create` | 创建支付分停车入场，留存返回的入场 ID |
| `parking.orders.create` | `vehicle.transactions.parking` | 提交异步停车扣费，核对原入场 ID 与受理状态 |
| `parking.orders.get` | `vehicle.transactions.get` | 按商户订单号查停车扣费与垫资还款状态 |
| `parking.refunds.create` | `refund.domestic.refunds.parking.create` | 支付分停车申请退款 |
| `parking.refunds.get` | `refund.domestic.refunds.parking.get` | 支付分停车按商户退款单号查退款 |
| `parking.services.find` | `vehicle.parking.services.find` | 按用户与车牌查询支付分停车开通状态 |
| `pay_score.orders.cancel` | `pay_score.service_order.cancel` | 取消未完成的支付分订单 |
| `pay_score.orders.complete` | `pay_score.service_order.complete` | 完结支付分订单并按实际明细收款 |
| `pay_score.orders.create` | `pay_score.service_order.create` | 创建支付分订单并获取确认页凭证 |
| `pay_score.orders.get` | `pay_score.service_order.get` | 按商户服务订单号或确认页查单 ID 查询支付分订单 |
| `pay_score.orders.modify` | `pay_score.service_order.modify` | 下调待支付的支付分订单金额 |
| `pay_score.orders.sync` | `pay_score.service_order.sync` | 同步已在其他渠道收款的支付分订单 |
| `pay_score.refunds.create` | `refund.domestic.refunds.pay_score.create` | 支付分申请退款，使用收款明细中的扣款单号 |
| `pay_score.refunds.get` | `refund.domestic.refunds.pay_score.get` | 支付分按商户退款单号查退款 |
| `profit_sharing.create` | `profit_sharing.orders.create` | 按接收方明细请求分账 |
| `profit_sharing.get` | `profit_sharing.orders.get` | 查询分账或解冻结果 |
| `profit_sharing.remaining` | `profit_sharing.transactions.amounts` | 查询订单剩余待分金额 |
| `profit_sharing.returns.create` | `profit_sharing.return_orders.create` | 向商户号接收方申请分账回退 |
| `profit_sharing.returns.get` | `profit_sharing.return_orders.get` | 按商户回退单号和商户分账单号查询分账回退结果 |
| `profit_sharing.unfreeze` | `profit_sharing.orders.unfreeze` | 解冻订单剩余待分资金 |
| `refunds.apply_abnormal` | `refund.domestic.refunds.apply_abnormal_refund` | 对异常退款单申请退至银行卡 |
| `refunds.create` | `refund.domestic.refunds.create` | 申请境内退款，受理后需另行确认最终结果 |
| `refunds.get` | `refund.domestic.refunds.get` | 按商户退款单号查询退款 |
| `transaction.app` | `pay.transactions.app` | APP 下单，获取预支付标识 |
| `transaction.h5` | `pay.transactions.h5` | H5 下单，获取收银台跳转链接 |
| `transaction.jsapi` | `pay.transactions.jsapi` | JSAPI 或小程序下单，获取预支付标识 |
| `transaction.native` | `pay.transactions.native` | Native 下单，获取二维码链接 |
| `transactions.close` | `pay.transactions.close` | 关闭未支付订单 |
| `transactions.get_by_out_trade_no` | `pay.transactions` | 按商户订单号查单 |
| `transactions.get_by_transaction_id` | `pay.transactions` | 按微信支付订单号查单 |
| `transfer_batches.create` | `transfer.batches.create` | 发起存量商家批次转账 |
| `transfer_batches.get_by_batch_id` | `transfer.batches.get` | 按微信批次单号查询 |
| `transfer_batches.get_by_out_batch_no` | `transfer.batches.get` | 按商家批次单号查询 |
| `transfer_batches.get_detail_by_batch_id` | `transfer.batches.details.get` | 按微信批次和明细单号查询 |
| `transfer_batches.get_detail_by_out_batch_no` | `transfer.batches.details.get` | 按商家批次和明细单号查询 |
| `transfer_batches.receipts.apply` | `transfer.bill_receipt.apply` | 申请批次电子回单 |
| `transfer_batches.receipts.apply_detail` | `transfer_detail.electronic_receipts.apply` | 申请转账明细电子回单 |
| `transfer_batches.receipts.get` | `transfer.bill_receipt.get` | 查询批次电子回单 |
| `transfer_batches.receipts.get_detail` | `transfer_detail.electronic_receipts.get` | 查询转账明细电子回单 |
| `transfers.authorizations.close` | `fund_app.mch_transfer.user_confirm_authorization.close` | 解除免确认收款授权 |
| `transfers.authorizations.create` | `fund_app.mch_transfer.user_confirm_authorization.create` | 单独发起免确认收款授权 |
| `transfers.authorizations.get` | `fund_app.mch_transfer.user_confirm_authorization.get` | 按商户侧授权单号查询免确认收款授权 |
| `transfers.cancel` | `fund_app.mch_transfer.transfer_bills.cancel` | 撤销待用户确认的转账 |
| `transfers.create` | `fund_app.mch_transfer.transfer_bills.create` | 发起用户确认收款的转账 |
| `transfers.create_authorized` | `fund_app.mch_transfer.transfer_bills.transfer` | 向已生效的授权账户转账 |
| `transfers.create_with_authorization` | `fund_app.mch_transfer.transfer_bills.pre_transfer_with_authorization` | 发起转账并引导用户授权免确认收款 |
| `transfers.get_by_out_bill_no` | `fund_app.mch_transfer.transfer_bills.get` | 按商户单号查询转账 |
| `transfers.get_by_transfer_bill_no` | `fund_app.mch_transfer.transfer_bills.get` | 按微信转账单号查询转账 |
| `transfers.receipts.apply_by_out_bill_no` | `fund_app.mch_transfer.elec_sign.apply` | 按商户转账单号申请电子回单 |
| `transfers.receipts.apply_by_transfer_bill_no` | `fund_app.mch_transfer.elec_sign.apply` | 按微信转账单号申请电子回单 |
| `transfers.receipts.get_by_out_bill_no` | `fund_app.mch_transfer.elec_sign.get` | 按商户转账单号查询电子回单 |
| `transfers.receipts.get_by_transfer_bill_no` | `fund_app.mch_transfer.elec_sign.get` | 按微信转账单号查询电子回单 |

## 合作伙伴

共 282 个操作，按原入口排序。

| 原入口 | 当前入口 | 操作 |
| --- | --- | --- |
| `banks.branches` | `capital.capital_lhh.banks.branches` | 查询支行列表 |
| `banks.corporate` | `capital.capital_lhh.banks.corporate_banking` | 查询对公银行列表 |
| `banks.personal` | `capital.capital_lhh.banks.personal_banking` | 查询对私银行列表 |
| `bills.fund_flow` | `bill.fund_flow_bill` | 申请服务商自身资金账单 |
| `bills.profit_sharing` | `profit_sharing.bills` | 申请分账账单，下载链接 30 秒内有效 |
| `bills.sub_merchant_fund_flow` | `bill.sub_merchant_fund_flow_bill` | 申请单个子商户的加密资金账单 |
| `bills.trade` | `bill.trade_bill` | 申请全部或指定子商户的交易账单 |
| `brand.applications.cancel` | `brand.applyments.cancel_applyment` | 撤销品牌入驻申请，提交前先核实状态 |
| `brand.applications.create` | `brand.applyments.create` | 提交品牌入驻资料，管理员姓名和证件号由 SDK 加密 |
| `brand.applications.get_by_applyment_id` | `brand.applyments.get` | 按微信支付申请单号查询品牌入驻状态 |
| `brand.applications.get_by_business_code` | `brand.applyments.get` | 按业务申请编号查询品牌入驻状态 |
| `brand.authorities.get` | `brand_basic.partner.brands.product_authorities.get` | 查询品牌当前生效的产品权限 |
| `brand.cards.cancel` | `brand.card.card_configs.cancel_applyment` | 撤销尚未发布的商家名片配置申请 |
| `brand.cards.create` | `brand.card.card_configs.create` | 提交商家名片全量配置并获取预览链接 |
| `brand.cards.get` | `brand.card.card_configs.get` | 查询商家名片配置申请状态 |
| `brand.cards.links.cancel` | `brand.card.card_links.cancel_applyment` | 撤销交易连接名片规则申请 |
| `brand.cards.links.create` | `brand.card.card_links.create` | 申请按交易场景连接商家名片 |
| `brand.cards.links.get` | `brand.card.card_links.get` | 按业务编号查询交易连接名片规则申请状态 |
| `brand.cards.links.list` | `brand.card.card_links.list` | 分页查询已生效的交易连接名片规则 |
| `brand.cards.links.unbind` | `brand.card.card_links.unbind_card_link` | 解除已生效的交易连接名片规则 |
| `brand.cards.preview` | `brand.card.card_configs.preview_url` | 发布前重新获取商家名片预览二维码链接 |
| `brand.cards.publish` | `brand.card.card_configs.publish` | 申请立即或定时发布商家名片 |
| `brand.members.cards.create` | `brand.partner.card_member.cards.create` | 创建普通会员卡模板，主动入会须提供权益、通知地址与协议 |
| `brand.members.cards.get` | `brand.partner.card_member.cards.get` | 查询会员卡模板信息 |
| `brand.members.cards.invalidate` | `brand.partner.card_member.cards.invalidate` | 作废会员卡模板，停止投放 |
| `brand.members.cards.list` | `brand.partner.card_member.cards.list` | 按品牌查询会员卡模板列表 |
| `brand.members.cards.update` | `brand.partner.card_member.cards.update` | 修改会员卡模板信息，仅提交变更项 |
| `brand.members.discount_activities.create` | `brand.partner.card_member.member_discount_activities.create` | 创建会员优惠活动，须继续核对活动状态和审核状态 |
| `brand.members.feeds.create` | `brand.partner.card_member.user_feeds.create` | 同步非微信支付渠道的会员动态 |
| `brand.members.points.confirm_exchange` | `brand.partner.card_member.user_points.exchange_coupon.confirm` | 同步积分兑券决策，按平台返回的最终结果处理积分 |
| `brand.members.points.sync` | `brand.partner.card_member.user_points.sync` | 同步会员积分余额 |
| `brand.members.pre_auth_tokens.create` | `brand.partner.card_member.pre_auth_tokens.create` | 创建一小时有效的入会组件预授权凭证 |
| `brand.members.user_cards.confirm` | `brand.partner.card_member.user_cards.confirm` | 同步入会组件或商家名片的开卡结果 |
| `brand.members.user_cards.get` | `brand.partner.card_member.user_cards.get` | 查询用户会员卡，自动解密开卡信息 |
| `brand.members.user_cards.import_by_openid` | `brand.partner.card_member.user_cards.import_by_openid` | 按 OpenID 导入存量会员卡，需提供唯一会员卡号 |
| `brand.members.user_cards.invalidate` | `brand.partner.card_member.user_cards.invalidate` | 取得用户同意后作废用户会员卡，操作不可逆 |
| `brand.members.user_cards.list` | `brand.partner.card_member.user_cards.list` | 查询用户在品牌下的会员卡 |
| `brand.members.user_cards.update` | `brand.partner.card_member.user_cards.update` | 修改已激活的用户会员卡，仅提交变更项 |
| `brand.profit_sharing.create` | `brand.profit_sharing.orders.create` | 申请品牌连锁分账，接收方姓名由 SDK 加密 |
| `brand.profit_sharing.get` | `brand.profit_sharing.orders.get` | 按收款商户、微信订单号与商户分账单号查询品牌分账或解冻 |
| `brand.profit_sharing.max_ratio` | `brand.profit_sharing.brand_configs` | 查询品牌最大分账比例，单位万分之一 |
| `brand.profit_sharing.remaining` | `brand.profit_sharing.orders.amounts` | 查询品牌订单剩余可分金额，单位分 |
| `brand.profit_sharing.returns.create` | `brand.profit_sharing.return_orders.create` | 向商户号接收方申请品牌分账回退 |
| `brand.profit_sharing.returns.get` | `brand.profit_sharing.return_orders.get` | 按原分账单号与商户回退单号查询品牌回退 |
| `brand.profit_sharing.unfreeze` | `brand.profit_sharing.finish_order` | 按新的商户分账单号解冻剩余资金 |
| `brand.stores.close` | `brand.partner.store.brand_stores.close` | 暂停品牌门店营业 |
| `brand.stores.create` | `brand.partner.store.brand_stores.create` | 创建品牌门店并提交资料审核 |
| `brand.stores.delete` | `brand.partner.store.brand_stores.delete` | 永久删除品牌门店，删除后无法恢复 |
| `brand.stores.get` | `brand.partner.store.brand_stores.get` | 查询品牌门店及审核结果 |
| `brand.stores.list` | `brand.partner.store.brand_stores.list` | 按品牌及营业状态分页查询门店 |
| `brand.stores.resume` | `brand.partner.store.brand_stores.resume` | 恢复品牌门店营业 |
| `brand.stores.update` | `brand.partner.store.brand_stores.update` | 部分更新品牌门店资料，修改资料可能触发审核 |
| `business_circle.get_authorization` | `business_circle.user_authorizations` | 查询商圈会员积分服务授权状态 |
| `business_circle.get_points_status` | `business_circle.users.points.commit_status` | 查询商圈会员当日待积分状态 |
| `business_circle.notify_points` | `business_circle.points.notify` | 同步商圈会员积分结果 |
| `business_circle.sync_parking` | `business_circle.parkings` | 同步商圈会员车辆进出场状态 |
| `combine_transaction.app` | `combine_transactions.app` | APP 合单下单 |
| `combine_transaction.h5` | `combine_transactions.h5` | H5 合单下单 |
| `combine_transaction.jsapi` | `combine_transactions.jsapi` | JSAPI 或小程序合单下单 |
| `combine_transaction.native` | `combine_transactions.native` | Native 合单下单 |
| `combine_transactions.get` | `combine_transactions` | 按合单商户订单号查询合单 |
| `complaints.complete` | `merchant_service.complaints_v2.complete` | 反馈投诉处理完成 |
| `complaints.get` | `merchant_service.complaints_v2.get` | 查询投诉单详情 |
| `complaints.history` | `merchant_service.complaints_v2.negotiation_historys` | 查询投诉单协商历史 |
| `complaints.images.download` | `merchant_service.images.download` | 下载投诉图片凭证 |
| `complaints.images.upload` | `merchant_service.images.upload` | 上传投诉反馈图片 |
| `complaints.list` | `merchant_service.complaints_v2.list` | 查询投诉单列表 |
| `complaints.notifications.create` | `merchant_service.complaint_notifications.create` | 创建投诉通知回调地址 |
| `complaints.notifications.delete` | `merchant_service.complaint_notifications.delete` | 删除投诉通知回调地址 |
| `complaints.notifications.get` | `merchant_service.complaint_notifications.get` | 查询投诉通知回调地址 |
| `complaints.notifications.update` | `merchant_service.complaint_notifications.update` | 更新投诉通知回调地址 |
| `complaints.respond` | `merchant_service.complaints_v2.response` | 回复投诉用户 |
| `complaints.respond_immediate` | `merchant_service.complaints_v2.response_immediate_service` | 回复需要即时服务的投诉单 |
| `complaints.update_refund_progress` | `merchant_service.complaints_v2.update_refund_progress` | 更新退款审批结果 |
| `ecommerce.applications.create` | `ecommerce.applyments.create` | 提交平台二级商户进件申请 |
| `ecommerce.applications.get_by_applyment_id` | `ecommerce.applyments.get` | 按微信支付申请单号查询二级商户申请状态 |
| `ecommerce.applications.get_by_out_request_no` | `ecommerce.applyments.get` | 按业务申请编号查询二级商户申请状态 |
| `ecommerce.applications.revoke_by_applyment_id` | `ecommerce.applyments.revoke` | 按微信支付申请单号撤销二级商户进件申请 |
| `ecommerce.applications.revoke_by_out_request_no` | `ecommerce.applyments.revoke` | 按业务申请编号撤销二级商户进件申请 |
| `ecommerce.balances.day_end` | `merchant.fund.day_end_balance` | 查询平台账户日终余额 |
| `ecommerce.balances.get` | `merchant.fund.balance.get` | 查询平台账户实时余额 |
| `ecommerce.balances.sub_merchants.day_end` | `ecommerce.fund.end_day_balance` | 查询二级商户账户日终余额 |
| `ecommerce.balances.sub_merchants.get` | `ecommerce.fund.balance.get` | 查询二级商户账户实时余额 |
| `ecommerce.bills.fund_flow` | `bill.fund_flow_bill.ecommerce` | 申请平台自身资金账单 |
| `ecommerce.bills.overseas` | `funds_to_oversea.bill_download_url` | 申请资金出境购付汇账单 |
| `ecommerce.bills.profit_sharing` | `profit_sharing.bills.ecommerce` | 申请分账账单，限普通服务商，链接 30 秒内有效 |
| `ecommerce.bills.sub_merchant_fund_flow` | `ecommerce.bill.fund_flow_bill` | 申请全部二级商户加密资金账单 |
| `ecommerce.bills.trade` | `bill.trade_bill.ecommerce` | 申请平台全部或指定二级商户的交易账单 |
| `ecommerce.bills.withdrawal_exceptions` | `merchant.fund.withdraw.bill_type` | 申请平台与二级商户提现异常文件 |
| `ecommerce.cancellations.create` | `ecommerce.account.apply_cancel_withdraw.create` | 提交二级商户注销或注销提现申请 |
| `ecommerce.cancellations.get_by_applyment_id` | `ecommerce.account.apply_cancel_withdraw.get` | 按微信支付申请单号查询注销提现状态 |
| `ecommerce.cancellations.get_by_out_request_no` | `ecommerce.account.apply_cancel_withdraw.get` | 按商户申请单号查询注销提现状态 |
| `ecommerce.cancellations.validate` | `ecommerce.account.apply_cancel_withdraw.validate_cancel` | 校验二级商户注销资格并查询实时余额 |
| `ecommerce.combine_transaction.app` | `combine_transactions.ecommerce.app` | 平台合单APP下单，支持指定补差金额 |
| `ecommerce.combine_transaction.h5` | `combine_transactions.ecommerce.h5` | 平台合单H5下单，支持指定补差金额 |
| `ecommerce.combine_transaction.jsapi` | `combine_transactions.ecommerce.jsapi` | 平台合单JSAPI下单，支持指定补差金额 |
| `ecommerce.combine_transaction.native` | `combine_transactions.ecommerce.native` | 平台合单NATIVE下单，支持指定补差金额 |
| `ecommerce.combine_transactions.close` | `combine_transactions.ecommerce.close` | 平台合单关闭订单 |
| `ecommerce.combine_transactions.get` | `combine_transactions.ecommerce` | 平台合单查询整单 |
| `ecommerce.legacy_cancellations.create` | `ecommerce.account.cancel_applications.create` | 旧流程提交二级商户注销申请，新增接入优先使用一体化注销提现 |
| `ecommerce.legacy_cancellations.get` | `ecommerce.account.cancel_applications.get` | 按原商户注销申请单号查旧流程进度，仅普通服务商 |
| `ecommerce.legacy_cancellations.upload` | `ecommerce.account.cancel_applications.media` | 上传旧版注销申请书图片，签名仅覆盖 file_name 和 file_digest |
| `ecommerce.legacy_cancellations.withdrawals.create` | `mch_operate.risk.withdrawl_apply.create` | 旧流程为已注销二级商户提交余额提现申请，结果不明时先查原单 |
| `ecommerce.legacy_cancellations.withdrawals.get_by_applyment_id` | `mch_operate.risk.withdrawl_apply.get` | 按微信支付提现申请单号查询旧流程出款状态与银行退票 |
| `ecommerce.legacy_cancellations.withdrawals.get_by_out_request_no` | `mch_operate.risk.withdrawl_apply.get` | 按商户提现申请单号查询旧流程出款状态与银行退票 |
| `ecommerce.overseas.create` | `funds_to_oversea.orders.create` | 申请资金出境，受理后用原商户出境单号查询结果 |
| `ecommerce.overseas.get` | `funds_to_oversea.orders.get` | 按原商户出境单号、二级商户和微信支付订单号查询出境结果 |
| `ecommerce.overseas.remaining` | `funds_to_oversea.transactions.available_abroad_amounts` | 按二级商户和微信支付订单号查询剩余可出境金额 |
| `ecommerce.profit_sharing.create` | `ecommerce.profit_sharing.orders.create` | 按平台二级商户和接收方明细请求电商分账 |
| `ecommerce.profit_sharing.get` | `ecommerce.profit_sharing.orders.get` | 查询电商分账或解冻结果，逐笔核对接收方 |
| `ecommerce.profit_sharing.remaining` | `ecommerce.profit_sharing.orders.amounts` | 查询电商订单剩余待分金额 |
| `ecommerce.profit_sharing.returns.create` | `ecommerce.profit_sharing.return_orders.create` | 对已完成且商户接收成功的明细发起电商分账回退 |
| `ecommerce.profit_sharing.returns.get` | `ecommerce.profit_sharing.return_orders.get` | 按原分账单与商户回退单号查询电商分账回退 |
| `ecommerce.profit_sharing.unfreeze` | `ecommerce.profit_sharing.finish_order` | 以新的分账单号解冻二级商户剩余待分资金 |
| `ecommerce.refunds.apply_abnormal` | `ecommerce.refunds.apply_abnormal_refund` | 对已确认异常的电商退款申请退至用户或商户银行卡 |
| `ecommerce.refunds.create` | `ecommerce.refunds.apply` | 申请电商退款，实际出资方和最终状态需查单确认 |
| `ecommerce.refunds.get_by_out_refund_no` | `ecommerce.refunds.get` | 按商户退款单号查询电商退款 |
| `ecommerce.refunds.get_by_refund_id` | `ecommerce.refunds.get` | 按微信支付退款单号查询电商退款 |
| `ecommerce.refunds.get_return_advance` | `ecommerce.refunds.return_advance.get` | 查询原垫付退款的回补结果 |
| `ecommerce.refunds.return_advance` | `ecommerce.refunds.return_advance.create` | 从二级商户回补已垫付的退款至平台账户 |
| `ecommerce.subject_changes.create` | `mch_alter_apply.mch_subject_alter_applyment.create` | 提交商户主体资料变更申请 |
| `ecommerce.subject_changes.get_by_apply_id` | `mch_alter_apply.mch_subject_alter_applyment.get` | 按微信支付申请单号查询主体变更申请 |
| `ecommerce.subject_changes.get_by_out_request_no` | `mch_alter_apply.mch_subject_alter_applyment.get` | 按商户号和业务申请编号查询主体变更申请 |
| `ecommerce.subject_changes.revoke` | `mch_alter_apply.mch_subject_alter_applyment.revoke` | 撤销编辑中、审核中或已驳回的主体变更申请，检查 result 确认是否成功 |
| `ecommerce.subjects.list_sub_merchants` | `ecommerce.subject_sub_merchants` | 按主体类型和证件号码分页查询子商户列表 |
| `ecommerce.transaction.app` | `pay.partner.transactions.ecommerce.app` | 平台普通支付APP下单，支持指定补差金额 |
| `ecommerce.transaction.h5` | `pay.partner.transactions.ecommerce.h5` | 平台普通支付H5下单，支持指定补差金额 |
| `ecommerce.transaction.jsapi` | `pay.partner.transactions.ecommerce.jsapi` | 平台普通支付JSAPI下单，支持指定补差金额 |
| `ecommerce.transaction.native` | `pay.partner.transactions.ecommerce.native` | 平台普通支付NATIVE下单，支持指定补差金额 |
| `ecommerce.transactions.close` | `pay.partner.transactions.ecommerce.close` | 平台普通支付关闭订单 |
| `ecommerce.transactions.get_by_out_trade_no` | `pay.partner.transactions.ecommerce` | 平台普通支付按商户订单号查询 |
| `ecommerce.transactions.get_by_transaction_id` | `pay.partner.transactions.ecommerce` | 平台普通支付按微信支付订单号查询 |
| `ecommerce.withdrawals.create` | `merchant.fund.withdraw.create` | 发起平台预约提现并保留原单参数 |
| `ecommerce.withdrawals.day_end.create` | `plat_solution.ecommerce.withdraw.day_end_balance_withdraw.create` | 发起二级商户按日终余额预约提现并保留原单参数 |
| `ecommerce.withdrawals.day_end.get` | `plat_solution.ecommerce.withdraw.day_end_balance_withdraw.get` | 按商户单号查询二级商户按日终余额预约提现状态 |
| `ecommerce.withdrawals.get_by_out_request_no` | `merchant.fund.withdraw.get` | 按商户单号查询平台预约提现状态 |
| `ecommerce.withdrawals.get_by_withdraw_id` | `merchant.fund.withdraw.get` | 按微信支付单号查询平台预约提现状态 |
| `ecommerce.withdrawals.sub_merchants.create` | `ecommerce.fund.withdraw.create` | 发起二级商户预约提现并保留原单参数 |
| `ecommerce.withdrawals.sub_merchants.get_by_out_request_no` | `ecommerce.fund.withdraw.get` | 按商户单号查询二级商户预约提现状态 |
| `ecommerce.withdrawals.sub_merchants.get_by_withdraw_id` | `ecommerce.fund.withdraw.get` | 按微信支付单号查询二级商户预约提现状态 |
| `invoice.applications.get` | `new_tax_control_fapiao.fapiao_applications.get` | 按申请单查询开票、冲红和插卡结果 |
| `invoice.applications.insert` | `new_tax_control_fapiao.fapiao_applications.insert_cards` | 将自行开具的发票插入卡包，受理后按申请单回查 |
| `invoice.applications.issue_general` | `new_tax_control_fapiao.fapiao_applications.issue_general` | 开具通用行业电子发票 |
| `invoice.applications.issue_passenger_transport` | `new_tax_control_fapiao.fapiao_applications.issue_passenger_transport` | 开具旅客运输行业电子发票 |
| `invoice.applications.issue_real_estate_leasing` | `new_tax_control_fapiao.fapiao_applications.real_estate_leasing` | 开具不动产租赁行业电子发票 |
| `invoice.applications.issue_refined_oil` | `new_tax_control_fapiao.fapiao_applications.issue_refined_oil` | 开具成品油行业电子发票 |
| `invoice.applications.reverse` | `new_tax_control_fapiao.fapiao_applications.reverse` | 申请冲红电子发票，受理后按申请单回查 |
| `invoice.files.get` | `new_tax_control_fapiao.fapiao_applications.fapiao_files.get` | 获取电子发票文件下载信息 |
| `invoice.files.upload` | `new_tax_control_fapiao.fapiao_applications.upload_fapiao_file` | 上传自行开具的 PDF 电子发票 |
| `invoice.merchants.check_status` | `new_tax_control_fapiao.merchant.check_status` | 检查子商户开票功能状态 |
| `invoice.merchants.configure` | `new_tax_control_fapiao.merchant.development_config` | 配置电子发票回调和账单入口 |
| `invoice.merchants.get_invite_url` | `new_tax_control_fapiao.fapiao_merchant.get_sp_invite_url` | 获取电子发票开通邀请链接 |
| `invoice.merchants.list_invited` | `new_tax_control_fapiao.fapiao_merchant.list_sp_invite_mch_info` | 分页查询邀请开通结果 |
| `invoice.templates.create` | `new_tax_control_fapiao.card_template.create` | 创建电子发票卡券模板 |
| `invoice.titles.get` | `new_tax_control_fapiao.user_title.get` | 查询用户填写的抬头 |
| `invoice.titles.get_url` | `new_tax_control_fapiao.user_title.title_url` | 获取用户抬头填写链接 |
| `legacy_violation_callbacks.get` | `merchant_risk_manage.violation_notifications.get` | 查询存量商户违规通知地址 |
| `legacy_violation_callbacks.remove` | `merchant_risk_manage.violation_notifications.delete` | 删除存量商户违规通知地址，删除后无法通过旧接口恢复 |
| `marketing.busi_favor.coupons.get` | `marketing.busi_favor.users.coupons.appids.get` | 按券码与用户身份查询商家券详情 |
| `marketing.busi_favor.coupons.list` | `marketing.busi_favor.users.coupons.list` | 按商户身份、批次及状态查询用户的商家券 |
| `marketing.delivery_plans.callbacks.set` | `marketing.partner.delivery_plan.notify_url` | 配置投放计划通知地址，路径中的服务商号取自签名配置 |
| `marketing.delivery_plans.create` | `marketing.partner.delivery_plan.delivery_plans.create` | 按品牌创建单券或多次优惠投放计划 |
| `marketing.delivery_plans.list` | `marketing.partner.delivery_plan.delivery_plans.delivery_plans` | 按品牌、计划和审核状态分页查询投放计划 |
| `marketing.delivery_plans.terminate` | `marketing.partner.delivery_plan.delivery_plans.terminate` | 终止投放计划，仅对路径签名，无请求正文 |
| `marketing.delivery_plans.update` | `marketing.partner.delivery_plan.delivery_plans.update` | 部分更新投放计划，修改名称需重新审核 |
| `marketing.favor.coupons.get` | `marketing.favor.users.coupons.get` | 查询代金券详情 |
| `marketing.favor.coupons.list` | `marketing.favor.users.coupons.list` | 按创建方或可核销商户查询用户券 |
| `marketing.favor.coupons.send` | `marketing.favor.users.coupons.send` | 发放指定批次代金券，可由授权发券方跨商户发放 |
| `marketing.favor.flows.refund` | `marketing.favor.stocks.refund_flow` | 申请批次退款明细，下载链接 30 秒有效 |
| `marketing.favor.flows.use` | `marketing.favor.stocks.use_flow` | 申请批次核销明细，下载链接 30 秒有效 |
| `marketing.favor.stocks.create` | `marketing.favor.coupon_stocks` | 创建代金券批次 |
| `marketing.gold_plan.change` | `gold_plan.merchants.change_gold_plan_status` | 按支付场景开通或关闭点金计划，默认 JSAPI |
| `marketing.gold_plan.change_receipt` | `gold_plan.merchants.change_custom_page_status` | 开通或关闭商家自定义小票 |
| `marketing.gold_plan.close_ads` | `gold_plan.merchants.close_advertising_show` | 关闭点金计划广告展示 |
| `marketing.gold_plan.open_ads` | `gold_plan.merchants.open_advertising_show` | 开通广告展示，可同时覆盖同业过滤标签 |
| `marketing.gold_plan.set_industry_filters` | `gold_plan.merchants.set_advertising_industry_filter` | 覆盖特约商户的同业过滤标签，最多三项 |
| `marketing.media.upload` | `marketing.favor.media.image_upload` | 上传营销图片，返回永久媒体地址 |
| `marketing.member_cards.set_rights` | `marketing.member_card_open.cards.codes.rights` | 更新微信会员卡积分、专享价、发票或专属咨询信息 |
| `marketing.pay_gifts.create` | `marketing.pay_gift_activity.unique_threshold_activity` | 创建支付有礼全场满额送，仅限仍有权限的存量接入 |
| `marketing.pay_gifts.get` | `marketing.pay_gift_activity.activities.get` | 查询存量支付有礼活动详情 |
| `marketing.pay_gifts.goods.list` | `marketing.pay_gift_activity.activities.goods.list` | 查询存量支付有礼活动的指定商品 |
| `marketing.pay_gifts.list` | `marketing.pay_gift_activity.activities.list` | 分页查询存量支付有礼活动，页码从零开始 |
| `marketing.pay_gifts.merchants.add` | `marketing.pay_gift_activity.activities.merchants.add` | 新增存量支付有礼活动的发券商户，须核对失败列表 |
| `marketing.pay_gifts.merchants.list` | `marketing.pay_gift_activity.activities.merchants.list` | 查询存量支付有礼活动的发券商户 |
| `marketing.pay_gifts.merchants.remove` | `marketing.pay_gift_activity.activities.merchants.delete` | 移除存量支付有礼活动的发券商户 |
| `marketing.pay_gifts.terminate` | `marketing.pay_gift_activity.activities.terminate` | 终止存量支付有礼活动，签名正文为空 |
| `marketing.product_coupons.callbacks.get` | `marketing.partner.product_coupon.notify_configs.get` | 查询服务商级商品券事件通知地址 |
| `marketing.product_coupons.callbacks.set` | `marketing.partner.product_coupon.notify_configs.set` | 设置服务商级领券与图片生成通知地址 |
| `marketing.product_coupons.create` | `marketing.partner.product_coupon.product_coupons.create` | 创建商品券及首个批次或批次组，须先设置回调地址 |
| `marketing.product_coupons.deactivate` | `marketing.partner.product_coupon.product_coupons.deactivate` | 失效商品券，核对品牌和原请求单号 |
| `marketing.product_coupons.get` | `marketing.partner.product_coupon.product_coupons.get` | 查询商品券范围、使用模式和生效状态 |
| `marketing.product_coupons.image_tasks.create` | `marketing.partner.product_coupon.image_generation_tasks.create` | 提交商品券拼图或抠图任务，任务号在服务商内唯一 |
| `marketing.product_coupons.image_tasks.get` | `marketing.partner.product_coupon.image_generation_tasks.get` | 按品牌、任务号和类型查询商品券头图生成结果 |
| `marketing.product_coupons.media.upload` | `marketing.partner.product_coupon.media.upload_image` | 上传商品券专用图片，签名仅覆盖元信息，返回 image_url |
| `marketing.product_coupons.stock_bundles.associate_stores` | `marketing.partner.product_coupon.product_coupons.stock_bundles.associate_stores` | 批量关联门店到批次组内所有批次 |
| `marketing.product_coupons.stock_bundles.create` | `marketing.partner.product_coupon.product_coupons.stock_bundles.create` | 添加多次优惠批次组，按优惠顺序批量建批 |
| `marketing.product_coupons.stock_bundles.disassociate_stores` | `marketing.partner.product_coupon.product_coupons.stock_bundles.disassociate_stores` | 解除批次组内所有批次与门店的关联 |
| `marketing.product_coupons.stock_bundles.update` | `marketing.partner.product_coupon.product_coupons.stock_bundles.update` | 批量修改同组所有轮次展示、通知或门店配置 |
| `marketing.product_coupons.stock_bundles.update_budget` | `marketing.partner.product_coupon.product_coupons.stock_bundles.update_budget` | 修改批次组总预算或首轮每日预算 |
| `marketing.product_coupons.stocks.associate_stores` | `marketing.partner.product_coupon.product_coupons.stocks.associate_stores` | 将品牌门店关联到指定单券批次 |
| `marketing.product_coupons.stocks.create` | `marketing.partner.product_coupon.product_coupons.stocks.create` | 为已生效的单券添加一个批次 |
| `marketing.product_coupons.stocks.deactivate` | `marketing.partner.product_coupon.product_coupons.stocks.deactivate` | 失效商品券批次，历史发券仍有效 |
| `marketing.product_coupons.stocks.disassociate_stores` | `marketing.partner.product_coupon.product_coupons.stocks.disassociate_stores` | 解除指定单券批次与品牌门店的关联 |
| `marketing.product_coupons.stocks.get` | `marketing.partner.product_coupon.product_coupons.stocks.get` | 查询单券批次或多次优惠的指定轮次 |
| `marketing.product_coupons.stocks.list` | `marketing.partner.product_coupon.product_coupons.stocks.list` | 分页查询商品券批次，支持按状态及批次组过滤 |
| `marketing.product_coupons.stocks.list_stores` | `marketing.partner.product_coupon.product_coupons.stocks.associated_stores` | 按批次分页查询已关联门店 |
| `marketing.product_coupons.stocks.update` | `marketing.partner.product_coupon.product_coupons.stocks.update` | 修改单券批次展示、通知或门店配置 |
| `marketing.product_coupons.stocks.update_budget` | `marketing.partner.product_coupon.product_coupons.stocks.update_budget` | 修改单券批次总预算或每日预算 |
| `marketing.product_coupons.stocks.upload_codes` | `marketing.partner.product_coupon.product_coupons.stocks.upload_coupon_codes` | 按批次预上传自定义券 Code |
| `marketing.product_coupons.update` | `marketing.partner.product_coupon.product_coupons.update` | 修改商品券展示或商品编码，仅影响新发券 |
| `marketing.product_coupons.user_bundles.deactivate` | `marketing.partner.product_coupon.users.coupon_bundles.deactivate` | 按用户券组 ID 失效整组商品券 |
| `marketing.product_coupons.user_bundles.pre_send` | `marketing.partner.product_coupon.users.pre_send_coupon_bundle` | 为多次优惠领券组件获取预发券凭据 |
| `marketing.product_coupons.user_bundles.send` | `marketing.partner.product_coupon.users.coupon_bundles.send` | 向用户发放多次优惠券组，首次只发第一张 |
| `marketing.product_coupons.users.confirm` | `marketing.partner.product_coupon.users.coupons.confirm` | 按发券事件逐张确认商品券 |
| `marketing.product_coupons.users.deactivate` | `marketing.partner.product_coupon.users.coupons.deactivate` | 失效用户持有的单券 |
| `marketing.product_coupons.users.get` | `marketing.partner.product_coupon.users.coupons.get` | 查询用户的单券或多次优惠券详情 |
| `marketing.product_coupons.users.list` | `marketing.partner.product_coupon.users.coupons.list` | 按品牌、状态或用户券组翻页查询用户商品券 |
| `marketing.product_coupons.users.pre_send` | `marketing.partner.product_coupon.users.pre_send_coupon` | 为单券领券组件获取预发券凭据 |
| `marketing.product_coupons.users.return_` | `marketing.partner.product_coupon.users.coupons.return_` | 退回用户已核销的商品券 |
| `marketing.product_coupons.users.send` | `marketing.partner.product_coupon.users.coupons.send` | 向用户发放单券，API_ASSIGN 需自定券码 |
| `marketing.product_coupons.users.use` | `marketing.partner.product_coupon.users.coupons.use` | 按微信支付单或支付分服务单核销用户商品券 |
| `media.upload` | `merchant.media.upload` | 上传图片或 PDF |
| `media.upload_video` | `merchant.media.video_upload` | 上传视频 |
| `medical.orders.create` | `med_ins.orders.create` | 创建医保自费混合订单 |
| `medical.orders.get_by_mix_trade_no` | `med_ins.orders.get` | 按医保自费混合订单号查单 |
| `medical.orders.get_by_out_trade_no` | `med_ins.orders.get` | 按下单方订单号查医保混合单 |
| `medical.refunds.notify` | `med_ins.refunds.notify` | 医保退款成功后主动同步结果 |
| `mobile_plus.contracts.get` | `mobile_plus.contract.query_contract_by_contract_no` | 按微信协议号查约，须核对本地签约记录 |
| `mobile_plus.contracts.get_by_out_contract_no` | `mobile_plus.contract.query_contract_by_out_contract_no` | 按方案和商户签约号查约，须传签约用户 OpenID |
| `mobile_plus.contracts.presign` | `mobile_plus.contract.presign` | 申请高速手机+预签约，仅开放小程序签约 |
| `mobile_plus.contracts.terminate` | `mobile_plus.contract.terminate_contract` | 发起高速手机+解约，解约中须查证，禁止循环重试 |
| `mobile_plus.refunds.create` | `refund.domestic.refunds.mobile_plus.create` | 高速手机免密申请退款 |
| `mobile_plus.refunds.get` | `refund.domestic.refunds.mobile_plus.get` | 高速手机免密按商户退款单号查退款 |
| `opening_confirmations.cancel` | `apply4subject.applyment.cancel` | 按业务申请编号或微信支付申请单号撤销开户意愿申请，结果不明时先查单 |
| `opening_confirmations.create` | `apply4subject.applyment.create` | 提交商户开户意愿确认申请，机构调用须指定渠道商户号 |
| `opening_confirmations.get` | `apply4subject.applyment.get` | 查询开户意愿申请单审核结果，审核通过后仍须核实授权 |
| `opening_confirmations.get_state` | `apply4subject.applyment.merchants.state` | 获取特约商户开户意愿确认授权状态 |
| `parking.entries.create` | `vehicle.parking.parkings.create` | 创建支付分停车入场，留存返回的入场 ID |
| `parking.orders.create` | `vehicle.transactions.parking` | 提交异步停车扣费，核对原入场 ID 与受理状态 |
| `parking.orders.get` | `vehicle.transactions.get` | 按商户订单号查停车扣费与垫资还款状态 |
| `parking.refunds.create` | `refund.domestic.refunds.parking.create` | 支付分停车申请退款 |
| `parking.refunds.get` | `refund.domestic.refunds.parking.get` | 支付分停车按商户退款单号查退款 |
| `parking.reminders.applications.create` | `parking.reminders.application.create` | 提交停车场进件申请 |
| `parking.reminders.applications.get` | `parking.reminders.application.query` | 按审核单号和商户停车场编号查询申请 |
| `parking.reminders.applications.withdraw` | `parking.reminders.application.withdraw` | 撤回停车场进件申请 |
| `parking.reminders.get_lot` | `parking.reminders.parking_lot` | 按商户或微信停车场编号查询启用情况 |
| `parking.reminders.query_fee` | `parking.reminders.parking_fee` | 主动查询停车费用和当前状态 |
| `parking.services.find` | `vehicle.parking.services.find` | 按用户与车牌查询支付分停车开通状态 |
| `pay_score.orders.cancel` | `pay_score.partner.service_order.cancel` | 取消未完成的支付分订单 |
| `pay_score.orders.complete` | `pay_score.partner.service_order.complete` | 完结支付分订单并按实际明细收款 |
| `pay_score.orders.create` | `pay_score.partner.service_order.create` | 创建支付分订单并获取确认页凭证 |
| `pay_score.orders.get` | `pay_score.partner.service_order.get` | 按商户服务订单号或确认页查单 ID 查询支付分订单 |
| `pay_score.orders.modify` | `pay_score.partner.service_order.modify` | 下调待支付的支付分订单金额 |
| `pay_score.orders.sync` | `pay_score.partner.service_order.sync` | 同步已在其他渠道收款的支付分订单 |
| `pay_score.refunds.create` | `refund.domestic.refunds.pay_score.create` | 支付分申请退款，使用收款明细中的扣款单号 |
| `pay_score.refunds.get` | `refund.domestic.refunds.pay_score.get` | 支付分按商户退款单号查退款 |
| `profit_sharing.create` | `profit_sharing.orders.create` | 按接收方明细请求分账 |
| `profit_sharing.get` | `profit_sharing.orders.get` | 查询分账或解冻结果 |
| `profit_sharing.max_ratio` | `profit_sharing.merchant_configs` | 查询特约商户最大分账比例 |
| `profit_sharing.remaining` | `profit_sharing.transactions.amounts` | 查询订单剩余待分金额 |
| `profit_sharing.returns.create` | `profit_sharing.return_orders.create` | 代特约商户向商户号接收方申请分账回退 |
| `profit_sharing.returns.get` | `profit_sharing.return_orders.get` | 按特约商户号及原商户单号查询分账回退结果 |
| `profit_sharing.unfreeze` | `profit_sharing.orders.unfreeze` | 解冻订单剩余待分资金 |
| `refunds.apply_abnormal` | `refund.domestic.refunds.apply_abnormal_refund` | 对异常退款单申请退至银行卡 |
| `refunds.create` | `refund.domestic.refunds.create` | 申请境内退款，受理后需另行确认最终结果 |
| `refunds.get` | `refund.domestic.refunds.get` | 按商户退款单号查询退款 |
| `sub_merchants.applications.create` | `applyment4sub.applyment.create` | 提交特约商户申请单 |
| `sub_merchants.applications.get_by_applyment_id` | `applyment4sub.applyment.get` | 按申请单号查询特约商户申请状态 |
| `sub_merchants.applications.get_by_business_code` | `applyment4sub.applyment.get` | 按业务申请编号查询特约商户申请状态 |
| `sub_merchants.limitations.get` | `mch_operation_manage.merchant_limitations.get` | 查询子商户管控情况 |
| `sub_merchants.settlement.get` | `apply4sub.sub_merchants.settlement.get` | 查询结算账户 |
| `sub_merchants.settlement.get_application` | `apply4sub.sub_merchants.application.get` | 查询结算账户修改申请状态 |
| `sub_merchants.settlement.modify` | `apply4sub.sub_merchants.modify_settlement` | 修改结算账户 |
| `sub_merchants.verifications.create` | `compliance.inactive_merchant_identity_verification.merchants.create` | 发起不活跃商户身份核实 |
| `sub_merchants.verifications.get` | `compliance.inactive_merchant_identity_verification.merchants.verifications.get` | 查询不活跃商户身份核实结果 |
| `transaction.app` | `pay.partner.transactions.app` | APP 下单，获取预支付标识 |
| `transaction.h5` | `pay.partner.transactions.h5` | H5 下单，获取收银台跳转链接 |
| `transaction.jsapi` | `pay.partner.transactions.jsapi` | JSAPI 或小程序下单，获取预支付标识 |
| `transaction.native` | `pay.partner.transactions.native` | Native 下单，获取二维码链接 |
| `transactions.close` | `pay.partner.transactions.close` | 关闭未支付订单 |
| `transactions.get_by_out_trade_no` | `pay.partner.transactions` | 按商户订单号查单 |
| `transactions.get_by_transaction_id` | `pay.partner.transactions` | 按微信支付订单号查单 |
