# 业务实体迁移表

这次调整移除了客户端上的业务资源树、字符串预热和通用下载入口。所有协议一次切换，不提供兼容别名。安装、凭据示例见 [README](../README.md)，各角色权限、请求模型和官方来源见 [API 索引](../API.md)。

## 先切换构造方式

| 协议 | 凭据 | 客户端 | 同步实体包 |
| --- | --- | --- | --- |
| V3 | `V3Credentials` | `Client`、`PartnerClient` | `wechatpay_next.api` |
| V2 | `v2.Credentials` | `v2.Client`、`v2.PartnerClient`、`v2.SandboxClient` | `wechatpay_next.v2.api` |
| x402 | `x402.Credentials` | `x402.Client` | `wechatpay_next.x402.api` |

将原来散列在客户端构造参数里的身份和密钥字段传给对应的凭据类，再用 `Client(credentials=credentials)` 创建会话。连接池、超时和重试选项仍归客户端管理。`partner_type` 只传给 V3 合作伙伴客户端。角色客户端支持两端。切换异步时，把实体包的 `api` 换成 `aio_api`，网络方法加 `await`。

### 从原异步客户端迁移

三个协议均已移除单独的异步客户端。将原来的 `AsyncClient`、`AsyncPartnerClient`、`AsyncSandboxClient` 分别换成同一协议下的 `Client`、`PartnerClient`、`SandboxClient`。原异步实体的导入路径、调用参数和 `await` 保持不变。

| 原异步客户端参数 | 统一客户端的异步参数 | 同步参数 |
| --- | --- | --- |
| `http_client` | `async_http_client` | `http_client` |
| `transport`（V3、x402） | `async_transport` | `transport` |
| `certificate_client`（V2） | `async_certificate_client` | `certificate_client` |

纯同步时使用 `with` 或 `close()`。只要涉及异步请求，使用 `async with` 或 `await client.aclose()`，在同一 asyncio 事件循环上完成异步调用和关闭。两个 API 可同时引用同一客户端。已有的同步业务方法应在事件循环以外执行，避免阻塞。

下表的旧入口相对于原客户端实例。将“模块”拼在对应实体包之后，导入最后一列使用的业务类。例如普通商户查单从 `wechatpay_next.api.pay.order` 导入 `OrderAPI`，调用 `OrderAPI(client).query(out_trade_no=number)`。服务商从同一模块导入 `PartnerOrderAPI`，调用 `PartnerOrderAPI(partner).query(sub_mchid=merchant, transaction_id=number)`。

## V3 固定出站

446 条操作按原始 ID 列出。20 组双标识操作共用方法，原有参数互斥和成对要求不变。对同一 HTTP 路径的多个产品，依据产品模块选择模型。预热改用 `orders = OrderAPI(client)` 和 `client.preload(orders.query, orders.jsapi)`，同步和异步实体可一起预热。

| 操作 ID | 旧入口 | 模块 | 新调用 |
| --- | --- | --- | --- |
| `v3.partner.brand.applications.cancel` | `brand.applyments.cancel_applyment` | `brand.application` | `PartnerApplicationAPI(client).cancel` |
| `v3.partner.brand.applications.create` | `brand.applyments.create` | `brand.application` | `PartnerApplicationAPI(client).create` |
| `v3.partner.brand.applications.getByBusinessCode` | `brand.applyments.get` | `brand.application` | `PartnerApplicationAPI(client).query` |
| `v3.partner.brand.applications.getByApplymentId` | `brand.applyments.get` | `brand.application` | `PartnerApplicationAPI(client).query` |
| `v3.partner.brand.authorities.get` | `brand_basic.partner.brands.product_authorities.get` | `brand.application` | `PartnerApplicationAPI(client).query_authorities` |
| `v3.partner.brand.cards.cancel` | `brand.card.card_configs.cancel_applyment` | `brand.card` | `PartnerCardAPI(client).cancel` |
| `v3.partner.brand.cards.links.cancel` | `brand.card.card_links.cancel_applyment` | `brand.card` | `PartnerCardAPI(client).cancel_link` |
| `v3.partner.brand.cards.create` | `brand.card.card_configs.create` | `brand.card` | `PartnerCardAPI(client).create` |
| `v3.partner.brand.cards.links.create` | `brand.card.card_links.create` | `brand.card` | `PartnerCardAPI(client).create_link` |
| `v3.partner.brand.cards.links.list` | `brand.card.card_links.list` | `brand.card` | `PartnerCardAPI(client).list_links` |
| `v3.partner.brand.cards.preview` | `brand.card.card_configs.preview_url` | `brand.card` | `PartnerCardAPI(client).preview_url` |
| `v3.partner.brand.cards.publish` | `brand.card.card_configs.publish` | `brand.card` | `PartnerCardAPI(client).publish` |
| `v3.partner.brand.cards.get` | `brand.card.card_configs.get` | `brand.card` | `PartnerCardAPI(client).query` |
| `v3.partner.brand.cards.links.get` | `brand.card.card_links.get` | `brand.card` | `PartnerCardAPI(client).query_link` |
| `v3.partner.brand.cards.links.unbind` | `brand.card.card_links.unbind_card_link` | `brand.card` | `PartnerCardAPI(client).unbind_link` |
| `v3.partner.brand.members.userCards.confirm` | `brand.partner.card_member.user_cards.confirm` | `brand.membership` | `PartnerMembershipAPI(client).confirm` |
| `v3.partner.brand.members.points.confirmExchange` | `brand.partner.card_member.user_points.exchange_coupon.confirm` | `brand.membership` | `PartnerMembershipAPI(client).confirm_exchange` |
| `v3.partner.brand.members.cards.create` | `brand.partner.card_member.cards.create` | `brand.membership` | `PartnerMembershipAPI(client).create_card` |
| `v3.partner.brand.members.discountActivities.create` | `brand.partner.card_member.member_discount_activities.create` | `brand.membership` | `PartnerMembershipAPI(client).create_discount` |
| `v3.partner.brand.members.preAuthTokens.create` | `brand.partner.card_member.pre_auth_tokens.create` | `brand.membership` | `PartnerMembershipAPI(client).create_pre_auth_token` |
| `v3.partner.brand.members.userCards.importByOpenid` | `brand.partner.card_member.user_cards.import_by_openid` | `brand.membership` | `PartnerMembershipAPI(client).import_by_openid` |
| `v3.partner.brand.members.cards.invalidate` | `brand.partner.card_member.cards.invalidate` | `brand.membership` | `PartnerMembershipAPI(client).invalidate_card` |
| `v3.partner.brand.members.userCards.invalidate` | `brand.partner.card_member.user_cards.invalidate` | `brand.membership` | `PartnerMembershipAPI(client).invalidate_user_card` |
| `v3.partner.brand.members.cards.list` | `brand.partner.card_member.cards.list` | `brand.membership` | `PartnerMembershipAPI(client).list_cards` |
| `v3.partner.brand.members.userCards.list` | `brand.partner.card_member.user_cards.list` | `brand.membership` | `PartnerMembershipAPI(client).list_user_cards` |
| `v3.partner.brand.members.cards.get` | `brand.partner.card_member.cards.get` | `brand.membership` | `PartnerMembershipAPI(client).query_card` |
| `v3.partner.brand.members.userCards.get` | `brand.partner.card_member.user_cards.get` | `brand.membership` | `PartnerMembershipAPI(client).query_user_card` |
| `v3.partner.brand.members.feeds.create` | `brand.partner.card_member.user_feeds.create` | `brand.membership` | `PartnerMembershipAPI(client).sync_activity` |
| `v3.partner.brand.members.points.sync` | `brand.partner.card_member.user_points.sync` | `brand.membership` | `PartnerMembershipAPI(client).sync_points` |
| `v3.partner.brand.members.cards.update` | `brand.partner.card_member.cards.update` | `brand.membership` | `PartnerMembershipAPI(client).update_card` |
| `v3.partner.brand.members.userCards.update` | `brand.partner.card_member.user_cards.update` | `brand.membership` | `PartnerMembershipAPI(client).update_user_card` |
| `v3.partner.brand.profitSharing.receivers.add` | `brand.profit_sharing.receivers.add` | `brand.profit_sharing` | `PartnerProfitSharingAPI(client).add_receiver` |
| `v3.partner.brand.profitSharing.create` | `brand.profit_sharing.orders.create` | `brand.profit_sharing` | `PartnerProfitSharingAPI(client).create` |
| `v3.partner.brand.profitSharing.returns.create` | `brand.profit_sharing.return_orders.create` | `brand.profit_sharing` | `PartnerProfitSharingAPI(client).create_return` |
| `v3.partner.brand.profitSharing.receivers.delete` | `brand.profit_sharing.receivers.delete` | `brand.profit_sharing` | `PartnerProfitSharingAPI(client).delete_receiver` |
| `v3.partner.brand.profitSharing.get` | `brand.profit_sharing.orders.get` | `brand.profit_sharing` | `PartnerProfitSharingAPI(client).query` |
| `v3.partner.brand.profitSharing.maxRatio` | `brand.profit_sharing.brand_configs` | `brand.profit_sharing` | `PartnerProfitSharingAPI(client).query_config` |
| `v3.partner.brand.profitSharing.remaining` | `brand.profit_sharing.orders.amounts` | `brand.profit_sharing` | `PartnerProfitSharingAPI(client).query_remaining_amount` |
| `v3.partner.brand.profitSharing.returns.get` | `brand.profit_sharing.return_orders.get` | `brand.profit_sharing` | `PartnerProfitSharingAPI(client).query_return` |
| `v3.partner.brand.profitSharing.unfreeze` | `brand.profit_sharing.finish_order` | `brand.profit_sharing` | `PartnerProfitSharingAPI(client).unfreeze` |
| `v3.partner.brand.stores.close` | `brand.partner.store.brand_stores.close` | `brand.store` | `PartnerStoreAPI(client).close` |
| `v3.partner.brand.stores.create` | `brand.partner.store.brand_stores.create` | `brand.store` | `PartnerStoreAPI(client).create` |
| `v3.partner.brand.stores.delete` | `brand.partner.store.brand_stores.delete` | `brand.store` | `PartnerStoreAPI(client).delete` |
| `v3.partner.brand.stores.list` | `brand.partner.store.brand_stores.list` | `brand.store` | `PartnerStoreAPI(client).list` |
| `v3.partner.brand.stores.get` | `brand.partner.store.brand_stores.get` | `brand.store` | `PartnerStoreAPI(client).query` |
| `v3.partner.brand.stores.resume` | `brand.partner.store.brand_stores.resume` | `brand.store` | `PartnerStoreAPI(client).resume` |
| `v3.partner.brand.stores.update` | `brand.partner.store.brand_stores.update` | `brand.store` | `PartnerStoreAPI(client).update` |
| `v3.partner.ecommerce.bills.overseas` | `funds_to_oversea.bill_download_url` | `cross_border.fund` | `PartnerFundAPI(client).apply_bill` |
| `v3.partner.ecommerce.overseas.create` | `funds_to_oversea.orders.create` | `cross_border.fund` | `PartnerFundAPI(client).create` |
| `v3.partner.ecommerce.overseas.get` | `funds_to_oversea.orders.get` | `cross_border.fund` | `PartnerFundAPI(client).query` |
| `v3.partner.ecommerce.overseas.remaining` | `funds_to_oversea.transactions.available_abroad_amounts` | `cross_border.fund` | `PartnerFundAPI(client).query_available_amount` |
| `v3.partner.invoice.applications.insert` | `new_tax_control_fapiao.fapiao_applications.insert_cards` | `invoice.application` | `PartnerApplicationAPI(client).insert_cards` |
| `v3.partner.invoice.applications.issueGeneral` | `new_tax_control_fapiao.fapiao_applications.issue_general` | `invoice.application` | `PartnerApplicationAPI(client).issue_general` |
| `v3.partner.invoice.applications.issuePassengerTransport` | `new_tax_control_fapiao.fapiao_applications.issue_passenger_transport` | `invoice.application` | `PartnerApplicationAPI(client).issue_passenger_transport` |
| `v3.partner.invoice.applications.issueRealEstateLeasing` | `new_tax_control_fapiao.fapiao_applications.real_estate_leasing` | `invoice.application` | `PartnerApplicationAPI(client).issue_real_estate_leasing` |
| `v3.partner.invoice.applications.issueRefinedOil` | `new_tax_control_fapiao.fapiao_applications.issue_refined_oil` | `invoice.application` | `PartnerApplicationAPI(client).issue_refined_oil` |
| `v3.partner.invoice.applications.get` | `new_tax_control_fapiao.fapiao_applications.get` | `invoice.application` | `PartnerApplicationAPI(client).query` |
| `v3.partner.invoice.applications.reverse` | `new_tax_control_fapiao.fapiao_applications.reverse` | `invoice.application` | `PartnerApplicationAPI(client).reverse` |
| `v3.partner.invoice.files.get` | `new_tax_control_fapiao.fapiao_applications.fapiao_files.get` | `invoice.file` | `PartnerFileAPI(client).query` |
| `v3.partner.invoice.files.upload` | `new_tax_control_fapiao.fapiao_applications.upload_fapiao_file` | `invoice.file` | `PartnerFileAPI(client).upload` |
| `v3.partner.invoice.merchants.getInviteUrl` | `new_tax_control_fapiao.fapiao_merchant.get_sp_invite_url` | `invoice.merchant` | `PartnerMerchantAPI(client).create_invite_url` |
| `v3.partner.invoice.templates.create` | `new_tax_control_fapiao.card_template.create` | `invoice.merchant` | `PartnerMerchantAPI(client).create_template` |
| `v3.partner.invoice.merchants.listInvited` | `new_tax_control_fapiao.fapiao_merchant.list_sp_invite_mch_info` | `invoice.merchant` | `PartnerMerchantAPI(client).list_invites` |
| `v3.partner.invoice.merchants.checkStatus` | `new_tax_control_fapiao.merchant.check_status` | `invoice.merchant` | `PartnerMerchantAPI(client).query_status` |
| `v3.partner.invoice.merchants.configure` | `new_tax_control_fapiao.merchant.development_config` | `invoice.merchant` | `PartnerMerchantAPI(client).set_development_config` |
| `v3.partner.invoice.titles.getUrl` | `new_tax_control_fapiao.user_title.title_url` | `invoice.title` | `PartnerTitleAPI(client).create_url` |
| `v3.partner.invoice.titles.get` | `new_tax_control_fapiao.user_title.get` | `invoice.title` | `PartnerTitleAPI(client).query` |
| `v3.marketing.busiFavor.coupons.list` | `marketing.busi_favor.users.coupons.list` | `marketing.busi_favor.coupon` | `CouponAPI(client).list` |
| `v3.marketing.busiFavor.coupons.get` | `marketing.busi_favor.users.coupons.appids.get` | `marketing.busi_favor.coupon` | `CouponAPI(client).query` |
| `v3.partner.marketing.busiFavor.coupons.list` | `marketing.busi_favor.users.coupons.list` | `marketing.busi_favor.coupon` | `PartnerCouponAPI(client).list` |
| `v3.partner.marketing.busiFavor.coupons.get` | `marketing.busi_favor.users.coupons.appids.get` | `marketing.busi_favor.coupon` | `PartnerCouponAPI(client).query` |
| `v3.partner.marketing.busiFavor.stocks.create` | `marketing.busi_favor.stocks.create` | `marketing.busi_favor.stock` | `PartnerStockAPI(client).create` |
| `v3.marketing.busiFavor.stocks.create` | `marketing.busi_favor.stocks.create` | `marketing.busi_favor.stock` | `StockAPI(client).create` |
| `v3.businessCircle.notifyPoints` | `business_circle.points.notify` | `marketing.business_circle` | `BusinessCircleAPI(client).notify_points` |
| `v3.businessCircle.getAuthorization` | `business_circle.user_authorizations` | `marketing.business_circle` | `BusinessCircleAPI(client).query_authorization` |
| `v3.businessCircle.getPointsStatus` | `business_circle.users.points.commit_status` | `marketing.business_circle` | `BusinessCircleAPI(client).query_points_status` |
| `v3.businessCircle.syncParking` | `business_circle.parkings` | `marketing.business_circle` | `BusinessCircleAPI(client).sync_parking` |
| `v3.partner.businessCircle.notifyPoints` | `business_circle.points.notify` | `marketing.business_circle` | `PartnerBusinessCircleAPI(client).notify_points` |
| `v3.partner.businessCircle.getAuthorization` | `business_circle.user_authorizations` | `marketing.business_circle` | `PartnerBusinessCircleAPI(client).query_authorization` |
| `v3.partner.businessCircle.getPointsStatus` | `business_circle.users.points.commit_status` | `marketing.business_circle` | `PartnerBusinessCircleAPI(client).query_points_status` |
| `v3.partner.businessCircle.syncParking` | `business_circle.parkings` | `marketing.business_circle` | `PartnerBusinessCircleAPI(client).sync_parking` |
| `v3.partner.marketing.deliveryPlans.create` | `marketing.partner.delivery_plan.delivery_plans.create` | `marketing.delivery_plan` | `PartnerDeliveryPlanAPI(client).create` |
| `v3.partner.marketing.deliveryPlans.list` | `marketing.partner.delivery_plan.delivery_plans.delivery_plans` | `marketing.delivery_plan` | `PartnerDeliveryPlanAPI(client).list` |
| `v3.partner.marketing.deliveryPlans.callbacks.set` | `marketing.partner.delivery_plan.notify_url` | `marketing.delivery_plan` | `PartnerDeliveryPlanAPI(client).set_notify_url` |
| `v3.partner.marketing.deliveryPlans.terminate` | `marketing.partner.delivery_plan.delivery_plans.terminate` | `marketing.delivery_plan` | `PartnerDeliveryPlanAPI(client).terminate` |
| `v3.partner.marketing.deliveryPlans.update` | `marketing.partner.delivery_plan.delivery_plans.update` | `marketing.delivery_plan` | `PartnerDeliveryPlanAPI(client).update` |
| `v3.marketing.favor.coupons.list` | `marketing.favor.users.coupons.list` | `marketing.favor.coupon` | `CouponAPI(client).list` |
| `v3.marketing.favor.coupons.get` | `marketing.favor.users.coupons.get` | `marketing.favor.coupon` | `CouponAPI(client).query` |
| `v3.marketing.favor.coupons.send` | `marketing.favor.users.coupons.send` | `marketing.favor.coupon` | `CouponAPI(client).send` |
| `v3.partner.marketing.favor.coupons.list` | `marketing.favor.users.coupons.list` | `marketing.favor.coupon` | `PartnerCouponAPI(client).list` |
| `v3.partner.marketing.favor.coupons.get` | `marketing.favor.users.coupons.get` | `marketing.favor.coupon` | `PartnerCouponAPI(client).query` |
| `v3.partner.marketing.favor.coupons.send` | `marketing.favor.users.coupons.send` | `marketing.favor.coupon` | `PartnerCouponAPI(client).send` |
| `v3.marketing.media.upload` | `marketing.favor.media.image_upload` | `marketing.favor.media` | `MediaAPI(client).upload_image` |
| `v3.partner.marketing.media.upload` | `marketing.favor.media.image_upload` | `marketing.favor.media` | `PartnerMediaAPI(client).upload_image` |
| `v3.marketing.favor.callbacks.get` | `marketing.favor.callbacks.get` | `marketing.favor.notification` | `NotificationAPI(client).query` |
| `v3.marketing.favor.callbacks.set` | `marketing.favor.callbacks.set` | `marketing.favor.notification` | `NotificationAPI(client).set` |
| `v3.partner.marketing.favor.callbacks.get` | `marketing.favor.callbacks.get` | `marketing.favor.notification` | `PartnerNotificationAPI(client).query` |
| `v3.partner.marketing.favor.callbacks.set` | `marketing.favor.callbacks.set` | `marketing.favor.notification` | `PartnerNotificationAPI(client).set` |
| `v3.partner.marketing.favor.flows.refund` | `marketing.favor.stocks.refund_flow` | `marketing.favor.stock` | `PartnerStockAPI(client).apply_refund_flow` |
| `v3.partner.marketing.favor.flows.use` | `marketing.favor.stocks.use_flow` | `marketing.favor.stock` | `PartnerStockAPI(client).apply_use_flow` |
| `v3.partner.marketing.favor.stocks.create` | `marketing.favor.coupon_stocks` | `marketing.favor.stock` | `PartnerStockAPI(client).create` |
| `v3.partner.marketing.favor.stocks.list` | `marketing.favor.stocks.list` | `marketing.favor.stock` | `PartnerStockAPI(client).list` |
| `v3.partner.marketing.favor.stocks.items` | `marketing.favor.stocks.items` | `marketing.favor.stock` | `PartnerStockAPI(client).list_items` |
| `v3.partner.marketing.favor.stocks.merchants` | `marketing.favor.stocks.merchants` | `marketing.favor.stock` | `PartnerStockAPI(client).list_merchants` |
| `v3.partner.marketing.favor.stocks.pause` | `marketing.favor.stocks.pause` | `marketing.favor.stock` | `PartnerStockAPI(client).pause` |
| `v3.partner.marketing.favor.stocks.get` | `marketing.favor.stocks.get` | `marketing.favor.stock` | `PartnerStockAPI(client).query` |
| `v3.partner.marketing.favor.stocks.restart` | `marketing.favor.stocks.restart` | `marketing.favor.stock` | `PartnerStockAPI(client).restart` |
| `v3.partner.marketing.favor.stocks.start` | `marketing.favor.stocks.start` | `marketing.favor.stock` | `PartnerStockAPI(client).start` |
| `v3.marketing.favor.flows.refund` | `marketing.favor.stocks.refund_flow` | `marketing.favor.stock` | `StockAPI(client).apply_refund_flow` |
| `v3.marketing.favor.flows.use` | `marketing.favor.stocks.use_flow` | `marketing.favor.stock` | `StockAPI(client).apply_use_flow` |
| `v3.marketing.favor.stocks.create` | `marketing.favor.coupon_stocks` | `marketing.favor.stock` | `StockAPI(client).create` |
| `v3.marketing.favor.stocks.list` | `marketing.favor.stocks.list` | `marketing.favor.stock` | `StockAPI(client).list` |
| `v3.marketing.favor.stocks.items` | `marketing.favor.stocks.items` | `marketing.favor.stock` | `StockAPI(client).list_items` |
| `v3.marketing.favor.stocks.merchants` | `marketing.favor.stocks.merchants` | `marketing.favor.stock` | `StockAPI(client).list_merchants` |
| `v3.marketing.favor.stocks.pause` | `marketing.favor.stocks.pause` | `marketing.favor.stock` | `StockAPI(client).pause` |
| `v3.marketing.favor.stocks.get` | `marketing.favor.stocks.get` | `marketing.favor.stock` | `StockAPI(client).query` |
| `v3.marketing.favor.stocks.restart` | `marketing.favor.stocks.restart` | `marketing.favor.stock` | `StockAPI(client).restart` |
| `v3.marketing.favor.stocks.start` | `marketing.favor.stocks.start` | `marketing.favor.stock` | `StockAPI(client).start` |
| `v3.partner.marketing.goldPlan.closeAds` | `gold_plan.merchants.close_advertising_show` | `marketing.gold_plan` | `PartnerGoldPlanAPI(client).disable_ads` |
| `v3.partner.marketing.goldPlan.openAds` | `gold_plan.merchants.open_advertising_show` | `marketing.gold_plan` | `PartnerGoldPlanAPI(client).enable_ads` |
| `v3.partner.marketing.goldPlan.setIndustryFilters` | `gold_plan.merchants.set_advertising_industry_filter` | `marketing.gold_plan` | `PartnerGoldPlanAPI(client).set_advertising_industry_filter` |
| `v3.partner.marketing.goldPlan.changeReceipt` | `gold_plan.merchants.change_custom_page_status` | `marketing.gold_plan` | `PartnerGoldPlanAPI(client).set_custom_page_status` |
| `v3.partner.marketing.goldPlan.change` | `gold_plan.merchants.change_gold_plan_status` | `marketing.gold_plan` | `PartnerGoldPlanAPI(client).set_status` |
| `v3.smartGuide.guides.assign` | `smart_guide.guides.assign` | `marketing.guide` | `GuideAPI(client).assign` |
| `v3.smartGuide.guides.create` | `smart_guide.guides.create` | `marketing.guide` | `GuideAPI(client).create` |
| `v3.smartGuide.guides.list` | `smart_guide.guides.list` | `marketing.guide` | `GuideAPI(client).list` |
| `v3.smartGuide.guides.update` | `smart_guide.guides.update` | `marketing.guide` | `GuideAPI(client).update` |
| `v3.partner.smartGuide.guides.assign` | `smart_guide.guides.assign` | `marketing.guide` | `PartnerGuideAPI(client).assign` |
| `v3.partner.smartGuide.guides.create` | `smart_guide.guides.create` | `marketing.guide` | `PartnerGuideAPI(client).create` |
| `v3.partner.smartGuide.guides.list` | `smart_guide.guides.list` | `marketing.guide` | `PartnerGuideAPI(client).list` |
| `v3.partner.smartGuide.guides.update` | `smart_guide.guides.update` | `marketing.guide` | `PartnerGuideAPI(client).update` |
| `v3.marketing.memberCards.setRights` | `marketing.member_card_open.cards.codes.rights` | `marketing.membership` | `MembershipAPI(client).update_rights` |
| `v3.partner.marketing.memberCards.setRights` | `marketing.member_card_open.cards.codes.rights` | `marketing.membership` | `PartnerMembershipAPI(client).update_rights` |
| `v3.partner.marketing.partnerships.build` | `marketing.partnerships.build` | `marketing.partnership` | `PartnerPartnershipAPI(client).create` |
| `v3.partner.marketing.partnerships.list` | `marketing.partnerships.list` | `marketing.partnership` | `PartnerPartnershipAPI(client).list` |
| `v3.marketing.partnerships.build` | `marketing.partnerships.build` | `marketing.partnership` | `PartnershipAPI(client).create` |
| `v3.marketing.partnerships.list` | `marketing.partnerships.list` | `marketing.partnership` | `PartnershipAPI(client).list` |
| `v3.marketing.payGifts.create` | `marketing.pay_gift_activity.unique_threshold_activity` | `marketing.pay_gift.activity` | `ActivityAPI(client).create` |
| `v3.marketing.payGifts.list` | `marketing.pay_gift_activity.activities.list` | `marketing.pay_gift.activity` | `ActivityAPI(client).list` |
| `v3.marketing.payGifts.get` | `marketing.pay_gift_activity.activities.get` | `marketing.pay_gift.activity` | `ActivityAPI(client).query` |
| `v3.marketing.payGifts.terminate` | `marketing.pay_gift_activity.activities.terminate` | `marketing.pay_gift.activity` | `ActivityAPI(client).terminate` |
| `v3.partner.marketing.payGifts.create` | `marketing.pay_gift_activity.unique_threshold_activity` | `marketing.pay_gift.activity` | `PartnerActivityAPI(client).create` |
| `v3.partner.marketing.payGifts.list` | `marketing.pay_gift_activity.activities.list` | `marketing.pay_gift.activity` | `PartnerActivityAPI(client).list` |
| `v3.partner.marketing.payGifts.get` | `marketing.pay_gift_activity.activities.get` | `marketing.pay_gift.activity` | `PartnerActivityAPI(client).query` |
| `v3.partner.marketing.payGifts.terminate` | `marketing.pay_gift_activity.activities.terminate` | `marketing.pay_gift.activity` | `PartnerActivityAPI(client).terminate` |
| `v3.marketing.payGifts.goods.list` | `marketing.pay_gift_activity.activities.goods.list` | `marketing.pay_gift.goods` | `GoodsAPI(client).list` |
| `v3.partner.marketing.payGifts.goods.list` | `marketing.pay_gift_activity.activities.goods.list` | `marketing.pay_gift.goods` | `PartnerGoodsAPI(client).list` |
| `v3.marketing.payGifts.merchants.add` | `marketing.pay_gift_activity.activities.merchants.add` | `marketing.pay_gift.merchant` | `MerchantAPI(client).add` |
| `v3.marketing.payGifts.merchants.remove` | `marketing.pay_gift_activity.activities.merchants.delete` | `marketing.pay_gift.merchant` | `MerchantAPI(client).delete` |
| `v3.marketing.payGifts.merchants.list` | `marketing.pay_gift_activity.activities.merchants.list` | `marketing.pay_gift.merchant` | `MerchantAPI(client).list` |
| `v3.partner.marketing.payGifts.merchants.add` | `marketing.pay_gift_activity.activities.merchants.add` | `marketing.pay_gift.merchant` | `PartnerMerchantAPI(client).add` |
| `v3.partner.marketing.payGifts.merchants.remove` | `marketing.pay_gift_activity.activities.merchants.delete` | `marketing.pay_gift.merchant` | `PartnerMerchantAPI(client).delete` |
| `v3.partner.marketing.payGifts.merchants.list` | `marketing.pay_gift_activity.activities.merchants.list` | `marketing.pay_gift.merchant` | `PartnerMerchantAPI(client).list` |
| `v3.partner.marketing.productCoupons.create` | `marketing.partner.product_coupon.product_coupons.create` | `marketing.product_coupon.coupon` | `PartnerCouponAPI(client).create` |
| `v3.partner.marketing.productCoupons.deactivate` | `marketing.partner.product_coupon.product_coupons.deactivate` | `marketing.product_coupon.coupon` | `PartnerCouponAPI(client).deactivate` |
| `v3.partner.marketing.productCoupons.get` | `marketing.partner.product_coupon.product_coupons.get` | `marketing.product_coupon.coupon` | `PartnerCouponAPI(client).query` |
| `v3.partner.marketing.productCoupons.update` | `marketing.partner.product_coupon.product_coupons.update` | `marketing.product_coupon.coupon` | `PartnerCouponAPI(client).update` |
| `v3.partner.marketing.productCoupons.imageTasks.create` | `marketing.partner.product_coupon.image_generation_tasks.create` | `marketing.product_coupon.image` | `PartnerImageAPI(client).create_task` |
| `v3.partner.marketing.productCoupons.imageTasks.get` | `marketing.partner.product_coupon.image_generation_tasks.get` | `marketing.product_coupon.image` | `PartnerImageAPI(client).query_task` |
| `v3.partner.marketing.productCoupons.media.upload` | `marketing.partner.product_coupon.media.upload_image` | `marketing.product_coupon.image` | `PartnerImageAPI(client).upload` |
| `v3.partner.marketing.productCoupons.callbacks.get` | `marketing.partner.product_coupon.notify_configs.get` | `marketing.product_coupon.notification` | `PartnerNotificationAPI(client).query` |
| `v3.partner.marketing.productCoupons.callbacks.set` | `marketing.partner.product_coupon.notify_configs.set` | `marketing.product_coupon.notification` | `PartnerNotificationAPI(client).set` |
| `v3.partner.marketing.productCoupons.stocks.associateStores` | `marketing.partner.product_coupon.product_coupons.stocks.associate_stores` | `marketing.product_coupon.stock` | `PartnerStockAPI(client).associate_stores` |
| `v3.partner.marketing.productCoupons.stocks.create` | `marketing.partner.product_coupon.product_coupons.stocks.create` | `marketing.product_coupon.stock` | `PartnerStockAPI(client).create` |
| `v3.partner.marketing.productCoupons.stocks.deactivate` | `marketing.partner.product_coupon.product_coupons.stocks.deactivate` | `marketing.product_coupon.stock` | `PartnerStockAPI(client).deactivate` |
| `v3.partner.marketing.productCoupons.stocks.disassociateStores` | `marketing.partner.product_coupon.product_coupons.stocks.disassociate_stores` | `marketing.product_coupon.stock` | `PartnerStockAPI(client).disassociate_stores` |
| `v3.partner.marketing.productCoupons.stocks.list` | `marketing.partner.product_coupon.product_coupons.stocks.list` | `marketing.product_coupon.stock` | `PartnerStockAPI(client).list` |
| `v3.partner.marketing.productCoupons.stocks.listStores` | `marketing.partner.product_coupon.product_coupons.stocks.associated_stores` | `marketing.product_coupon.stock` | `PartnerStockAPI(client).list_stores` |
| `v3.partner.marketing.productCoupons.stocks.get` | `marketing.partner.product_coupon.product_coupons.stocks.get` | `marketing.product_coupon.stock` | `PartnerStockAPI(client).query` |
| `v3.partner.marketing.productCoupons.stocks.update` | `marketing.partner.product_coupon.product_coupons.stocks.update` | `marketing.product_coupon.stock` | `PartnerStockAPI(client).update` |
| `v3.partner.marketing.productCoupons.stocks.updateBudget` | `marketing.partner.product_coupon.product_coupons.stocks.update_budget` | `marketing.product_coupon.stock` | `PartnerStockAPI(client).update_budget` |
| `v3.partner.marketing.productCoupons.stocks.uploadCodes` | `marketing.partner.product_coupon.product_coupons.stocks.upload_coupon_codes` | `marketing.product_coupon.stock` | `PartnerStockAPI(client).upload_coupon_codes` |
| `v3.partner.marketing.productCoupons.stockBundles.associateStores` | `marketing.partner.product_coupon.product_coupons.stock_bundles.associate_stores` | `marketing.product_coupon.stock_bundle` | `PartnerStockBundleAPI(client).associate_stores` |
| `v3.partner.marketing.productCoupons.stockBundles.create` | `marketing.partner.product_coupon.product_coupons.stock_bundles.create` | `marketing.product_coupon.stock_bundle` | `PartnerStockBundleAPI(client).create` |
| `v3.partner.marketing.productCoupons.stockBundles.disassociateStores` | `marketing.partner.product_coupon.product_coupons.stock_bundles.disassociate_stores` | `marketing.product_coupon.stock_bundle` | `PartnerStockBundleAPI(client).disassociate_stores` |
| `v3.partner.marketing.productCoupons.stockBundles.update` | `marketing.partner.product_coupon.product_coupons.stock_bundles.update` | `marketing.product_coupon.stock_bundle` | `PartnerStockBundleAPI(client).update` |
| `v3.partner.marketing.productCoupons.stockBundles.updateBudget` | `marketing.partner.product_coupon.product_coupons.stock_bundles.update_budget` | `marketing.product_coupon.stock_bundle` | `PartnerStockBundleAPI(client).update_budget` |
| `v3.partner.marketing.productCoupons.userBundles.deactivate` | `marketing.partner.product_coupon.users.coupon_bundles.deactivate` | `marketing.product_coupon.user_bundle` | `PartnerUserBundleAPI(client).deactivate` |
| `v3.partner.marketing.productCoupons.userBundles.preSend` | `marketing.partner.product_coupon.users.pre_send_coupon_bundle` | `marketing.product_coupon.user_bundle` | `PartnerUserBundleAPI(client).pre_send` |
| `v3.partner.marketing.productCoupons.userBundles.send` | `marketing.partner.product_coupon.users.coupon_bundles.send` | `marketing.product_coupon.user_bundle` | `PartnerUserBundleAPI(client).send` |
| `v3.partner.marketing.productCoupons.users.confirm` | `marketing.partner.product_coupon.users.coupons.confirm` | `marketing.product_coupon.user_coupon` | `PartnerUserCouponAPI(client).confirm` |
| `v3.partner.marketing.productCoupons.users.deactivate` | `marketing.partner.product_coupon.users.coupons.deactivate` | `marketing.product_coupon.user_coupon` | `PartnerUserCouponAPI(client).deactivate` |
| `v3.partner.marketing.productCoupons.users.list` | `marketing.partner.product_coupon.users.coupons.list` | `marketing.product_coupon.user_coupon` | `PartnerUserCouponAPI(client).list` |
| `v3.partner.marketing.productCoupons.users.preSend` | `marketing.partner.product_coupon.users.pre_send_coupon` | `marketing.product_coupon.user_coupon` | `PartnerUserCouponAPI(client).pre_send` |
| `v3.partner.marketing.productCoupons.users.get` | `marketing.partner.product_coupon.users.coupons.get` | `marketing.product_coupon.user_coupon` | `PartnerUserCouponAPI(client).query` |
| `v3.partner.marketing.productCoupons.users.return` | `marketing.partner.product_coupon.users.coupons.return_` | `marketing.product_coupon.user_coupon` | `PartnerUserCouponAPI(client).return_` |
| `v3.partner.marketing.productCoupons.users.send` | `marketing.partner.product_coupon.users.coupons.send` | `marketing.product_coupon.user_coupon` | `PartnerUserCouponAPI(client).send` |
| `v3.partner.marketing.productCoupons.users.use` | `marketing.partner.product_coupon.users.coupons.use` | `marketing.product_coupon.user_coupon` | `PartnerUserCouponAPI(client).use` |
| `v3.medical.orders.create` | `med_ins.orders.create` | `medical.order` | `OrderAPI(client).create` |
| `v3.medical.orders.getByMixTradeNo` | `med_ins.orders.get` | `medical.order` | `OrderAPI(client).query` |
| `v3.medical.orders.getByOutTradeNo` | `med_ins.orders.get` | `medical.order` | `OrderAPI(client).query` |
| `v3.partner.medical.orders.create` | `med_ins.orders.create` | `medical.order` | `PartnerOrderAPI(client).create` |
| `v3.partner.medical.orders.getByMixTradeNo` | `med_ins.orders.get` | `medical.order` | `PartnerOrderAPI(client).query` |
| `v3.partner.medical.orders.getByOutTradeNo` | `med_ins.orders.get` | `medical.order` | `PartnerOrderAPI(client).query` |
| `v3.partner.medical.refunds.notify` | `med_ins.refunds.notify` | `medical.refund` | `PartnerRefundAPI(client).notify` |
| `v3.medical.refunds.notify` | `med_ins.refunds.notify` | `medical.refund` | `RefundAPI(client).notify` |
| `v3.partner.openingConfirmations.cancel` | `apply4subject.applyment.cancel` | `merchant.account_intent` | `PartnerAccountIntentAPI(client).cancel` |
| `v3.partner.openingConfirmations.create` | `apply4subject.applyment.create` | `merchant.account_intent` | `PartnerAccountIntentAPI(client).create` |
| `v3.partner.openingConfirmations.get` | `apply4subject.applyment.get` | `merchant.account_intent` | `PartnerAccountIntentAPI(client).query` |
| `v3.partner.openingConfirmations.getState` | `apply4subject.applyment.merchants.state` | `merchant.account_intent` | `PartnerAccountIntentAPI(client).query_authorization` |
| `v3.partner.subMerchants.applications.create` | `applyment4sub.applyment.create` | `merchant.application` | `PartnerApplicationAPI(client).create` |
| `v3.partner.subMerchants.applications.getByApplymentId` | `applyment4sub.applyment.get` | `merchant.application` | `PartnerApplicationAPI(client).query` |
| `v3.partner.subMerchants.applications.getByBusinessCode` | `applyment4sub.applyment.get` | `merchant.application` | `PartnerApplicationAPI(client).query` |
| `v3.partner.banks.branches` | `capital.capital_lhh.banks.branches` | `merchant.bank` | `PartnerBankAPI(client).list_branches` |
| `v3.partner.banks.corporate` | `capital.capital_lhh.banks.corporate_banking` | `merchant.bank` | `PartnerBankAPI(client).list_corporate` |
| `v3.partner.banks.personal` | `capital.capital_lhh.banks.personal_banking` | `merchant.bank` | `PartnerBankAPI(client).list_personal` |
| `v3.partner.media.upload` | `merchant.media.upload` | `merchant.media` | `PartnerMediaAPI(client).upload` |
| `v3.partner.media.uploadVideo` | `merchant.media.video_upload` | `merchant.media` | `PartnerMediaAPI(client).upload_video` |
| `v3.partner.legacyViolationCallbacks.remove` | `merchant_risk_manage.violation_notifications.delete` | `merchant.risk` | `PartnerRiskAPI(client).delete_violation_notification` |
| `v3.partner.subMerchants.limitations.get` | `mch_operation_manage.merchant_limitations.get` | `merchant.risk` | `PartnerRiskAPI(client).query_limitations` |
| `v3.partner.subMerchants.verifications.get` | `compliance.inactive_merchant_identity_verification.merchants.verifications.get` | `merchant.risk` | `PartnerRiskAPI(client).query_verification` |
| `v3.partner.legacyViolationCallbacks.get` | `merchant_risk_manage.violation_notifications.get` | `merchant.risk` | `PartnerRiskAPI(client).query_violation_notification` |
| `v3.partner.subMerchants.verifications.create` | `compliance.inactive_merchant_identity_verification.merchants.create` | `merchant.risk` | `PartnerRiskAPI(client).start_verification` |
| `v3.complaints.complete` | `merchant_service.complaints_v2.complete` | `merchant.service.complaint` | `ComplaintAPI(client).complete` |
| `v3.complaints.list` | `merchant_service.complaints_v2.list` | `merchant.service.complaint` | `ComplaintAPI(client).list` |
| `v3.complaints.history` | `merchant_service.complaints_v2.negotiation_historys` | `merchant.service.complaint` | `ComplaintAPI(client).list_history` |
| `v3.complaints.get` | `merchant_service.complaints_v2.get` | `merchant.service.complaint` | `ComplaintAPI(client).query` |
| `v3.complaints.respond` | `merchant_service.complaints_v2.response` | `merchant.service.complaint` | `ComplaintAPI(client).reply` |
| `v3.complaints.respondImmediate` | `merchant_service.complaints_v2.response_immediate_service` | `merchant.service.complaint` | `ComplaintAPI(client).reply_immediately` |
| `v3.complaints.updateRefundProgress` | `merchant_service.complaints_v2.update_refund_progress` | `merchant.service.complaint` | `ComplaintAPI(client).update_refund_progress` |
| `v3.partner.complaints.complete` | `merchant_service.complaints_v2.complete` | `merchant.service.complaint` | `PartnerComplaintAPI(client).complete` |
| `v3.partner.complaints.list` | `merchant_service.complaints_v2.list` | `merchant.service.complaint` | `PartnerComplaintAPI(client).list` |
| `v3.partner.complaints.history` | `merchant_service.complaints_v2.negotiation_historys` | `merchant.service.complaint` | `PartnerComplaintAPI(client).list_history` |
| `v3.partner.complaints.get` | `merchant_service.complaints_v2.get` | `merchant.service.complaint` | `PartnerComplaintAPI(client).query` |
| `v3.partner.complaints.respond` | `merchant_service.complaints_v2.response` | `merchant.service.complaint` | `PartnerComplaintAPI(client).reply` |
| `v3.partner.complaints.respondImmediate` | `merchant_service.complaints_v2.response_immediate_service` | `merchant.service.complaint` | `PartnerComplaintAPI(client).reply_immediately` |
| `v3.partner.complaints.updateRefundProgress` | `merchant_service.complaints_v2.update_refund_progress` | `merchant.service.complaint` | `PartnerComplaintAPI(client).update_refund_progress` |
| `v3.complaints.images.download` | `merchant_service.images.download` | `merchant.service.image` | `ImageAPI(client).download` |
| `v3.complaints.images.upload` | `merchant_service.images.upload` | `merchant.service.image` | `ImageAPI(client).upload` |
| `v3.partner.complaints.images.download` | `merchant_service.images.download` | `merchant.service.image` | `PartnerImageAPI(client).download` |
| `v3.partner.complaints.images.upload` | `merchant_service.images.upload` | `merchant.service.image` | `PartnerImageAPI(client).upload` |
| `v3.complaints.notifications.create` | `merchant_service.complaint_notifications.create` | `merchant.service.notification` | `NotificationAPI(client).create` |
| `v3.complaints.notifications.delete` | `merchant_service.complaint_notifications.delete` | `merchant.service.notification` | `NotificationAPI(client).delete` |
| `v3.complaints.notifications.get` | `merchant_service.complaint_notifications.get` | `merchant.service.notification` | `NotificationAPI(client).query` |
| `v3.complaints.notifications.update` | `merchant_service.complaint_notifications.update` | `merchant.service.notification` | `NotificationAPI(client).update` |
| `v3.partner.complaints.notifications.create` | `merchant_service.complaint_notifications.create` | `merchant.service.notification` | `PartnerNotificationAPI(client).create` |
| `v3.partner.complaints.notifications.delete` | `merchant_service.complaint_notifications.delete` | `merchant.service.notification` | `PartnerNotificationAPI(client).delete` |
| `v3.partner.complaints.notifications.get` | `merchant_service.complaint_notifications.get` | `merchant.service.notification` | `PartnerNotificationAPI(client).query` |
| `v3.partner.complaints.notifications.update` | `merchant_service.complaint_notifications.update` | `merchant.service.notification` | `PartnerNotificationAPI(client).update` |
| `v3.partner.subMerchants.settlement.get` | `apply4sub.sub_merchants.settlement.get` | `merchant.settlement` | `PartnerSettlementAPI(client).query` |
| `v3.partner.subMerchants.settlement.getApplication` | `apply4sub.sub_merchants.application.get` | `merchant.settlement` | `PartnerSettlementAPI(client).query_application` |
| `v3.partner.subMerchants.settlement.modify` | `apply4sub.sub_merchants.modify_settlement` | `merchant.settlement` | `PartnerSettlementAPI(client).update` |
| `v3.partner.ecommerce.subjectChanges.create` | `mch_alter_apply.mch_subject_alter_applyment.create` | `merchant.subject_change` | `PartnerSubjectChangeAPI(client).create` |
| `v3.partner.ecommerce.subjectChanges.getByOutRequestNo` | `mch_alter_apply.mch_subject_alter_applyment.get` | `merchant.subject_change` | `PartnerSubjectChangeAPI(client).query` |
| `v3.partner.ecommerce.subjectChanges.getByApplyId` | `mch_alter_apply.mch_subject_alter_applyment.get` | `merchant.subject_change` | `PartnerSubjectChangeAPI(client).query` |
| `v3.partner.ecommerce.subjectChanges.revoke` | `mch_alter_apply.mch_subject_alter_applyment.revoke` | `merchant.subject_change` | `PartnerSubjectChangeAPI(client).revoke` |
| `v3.partner.parking.reminders.applications.create` | `parking.reminders.application.create` | `parking.application` | `PartnerApplicationAPI(client).create` |
| `v3.partner.parking.reminders.applications.list` | `parking.reminders.applications.list` | `parking.application` | `PartnerApplicationAPI(client).list` |
| `v3.partner.parking.reminders.applications.get` | `parking.reminders.application.query` | `parking.application` | `PartnerApplicationAPI(client).query` |
| `v3.partner.parking.reminders.applications.withdraw` | `parking.reminders.application.withdraw` | `parking.application` | `PartnerApplicationAPI(client).withdraw` |
| `v3.partner.parking.reminders.entry` | `parking.reminders.entry` | `parking.reminder` | `PartnerReminderAPI(client).entry` |
| `v3.partner.parking.reminders.exit` | `parking.reminders.exit` | `parking.reminder` | `PartnerReminderAPI(client).exit` |
| `v3.partner.parking.reminders.extPayment` | `parking.reminders.ext_payment` | `parking.reminder` | `PartnerReminderAPI(client).ext_payment` |
| `v3.partner.parking.reminders.payment` | `parking.reminders.payment` | `parking.reminder` | `PartnerReminderAPI(client).payment` |
| `v3.partner.parking.reminders.queryFee` | `parking.reminders.parking_fee` | `parking.reminder` | `PartnerReminderAPI(client).query_fee` |
| `v3.partner.parking.reminders.getLot` | `parking.reminders.parking_lot` | `parking.reminder` | `PartnerReminderAPI(client).query_parking_lot` |
| `v3.bills.fundFlow` | `bill.fund_flow_bill` | `pay.bill` | `BillAPI(client).apply_fund_flow` |
| `v3.bills.trade` | `bill.trade_bill` | `pay.bill` | `BillAPI(client).apply_trade` |
| `v3.partner.bills.fundFlow` | `bill.fund_flow_bill` | `pay.bill` | `PartnerBillAPI(client).apply_fund_flow` |
| `v3.partner.bills.subMerchantFundFlow` | `bill.sub_merchant_fund_flow_bill` | `pay.bill` | `PartnerBillAPI(client).apply_sub_merchant_fund_flow` |
| `v3.partner.bills.trade` | `bill.trade_bill` | `pay.bill` | `PartnerBillAPI(client).apply_trade` |
| `v3.combineTransaction.app` | `combine_transactions.app` | `pay.combine_order` | `CombineOrderAPI(client).app` |
| `v3.combineTransactions.close` | `combine_transactions.close` | `pay.combine_order` | `CombineOrderAPI(client).close` |
| `v3.combineTransaction.h5` | `combine_transactions.h5` | `pay.combine_order` | `CombineOrderAPI(client).h5` |
| `v3.combineTransaction.jsapi` | `combine_transactions.jsapi` | `pay.combine_order` | `CombineOrderAPI(client).jsapi` |
| `v3.combineTransaction.native` | `combine_transactions.native` | `pay.combine_order` | `CombineOrderAPI(client).native` |
| `v3.combineTransactions.get` | `combine_transactions` | `pay.combine_order` | `CombineOrderAPI(client).query` |
| `v3.partner.combineTransaction.app` | `combine_transactions.app` | `pay.combine_order` | `PartnerCombineOrderAPI(client).app` |
| `v3.partner.combineTransactions.close` | `combine_transactions.close` | `pay.combine_order` | `PartnerCombineOrderAPI(client).close` |
| `v3.partner.combineTransaction.h5` | `combine_transactions.h5` | `pay.combine_order` | `PartnerCombineOrderAPI(client).h5` |
| `v3.partner.combineTransaction.jsapi` | `combine_transactions.jsapi` | `pay.combine_order` | `PartnerCombineOrderAPI(client).jsapi` |
| `v3.partner.combineTransaction.native` | `combine_transactions.native` | `pay.combine_order` | `PartnerCombineOrderAPI(client).native` |
| `v3.partner.combineTransactions.get` | `combine_transactions` | `pay.combine_order` | `PartnerCombineOrderAPI(client).query` |
| `v3.partner.ecommerce.bills.fundFlow` | `bill.fund_flow_bill.ecommerce` | `pay.ecommerce.bill` | `PartnerBillAPI(client).apply_platform_fund_flow` |
| `v3.partner.ecommerce.bills.profitSharing` | `profit_sharing.bills.ecommerce` | `pay.ecommerce.bill` | `PartnerBillAPI(client).apply_profit_sharing` |
| `v3.partner.ecommerce.bills.subMerchantFundFlow` | `ecommerce.bill.fund_flow_bill` | `pay.ecommerce.bill` | `PartnerBillAPI(client).apply_sub_merchant_fund_flow` |
| `v3.partner.ecommerce.bills.trade` | `bill.trade_bill.ecommerce` | `pay.ecommerce.bill` | `PartnerBillAPI(client).apply_trade` |
| `v3.partner.ecommerce.cancellations.create` | `ecommerce.account.apply_cancel_withdraw.create` | `pay.ecommerce.cancellation` | `PartnerCancellationAPI(client).create` |
| `v3.partner.ecommerce.cancellations.getByOutRequestNo` | `ecommerce.account.apply_cancel_withdraw.get` | `pay.ecommerce.cancellation` | `PartnerCancellationAPI(client).query` |
| `v3.partner.ecommerce.cancellations.getByApplymentId` | `ecommerce.account.apply_cancel_withdraw.get` | `pay.ecommerce.cancellation` | `PartnerCancellationAPI(client).query` |
| `v3.partner.ecommerce.cancellations.validate` | `ecommerce.account.apply_cancel_withdraw.validate_cancel` | `pay.ecommerce.cancellation` | `PartnerCancellationAPI(client).validate` |
| `v3.partner.ecommerce.combineTransaction.app` | `combine_transactions.ecommerce.app` | `pay.ecommerce.combine_order` | `PartnerCombineOrderAPI(client).app` |
| `v3.partner.ecommerce.combineTransactions.close` | `combine_transactions.ecommerce.close` | `pay.ecommerce.combine_order` | `PartnerCombineOrderAPI(client).close` |
| `v3.partner.ecommerce.combineTransaction.h5` | `combine_transactions.ecommerce.h5` | `pay.ecommerce.combine_order` | `PartnerCombineOrderAPI(client).h5` |
| `v3.partner.ecommerce.combineTransaction.jsapi` | `combine_transactions.ecommerce.jsapi` | `pay.ecommerce.combine_order` | `PartnerCombineOrderAPI(client).jsapi` |
| `v3.partner.ecommerce.combineTransaction.native` | `combine_transactions.ecommerce.native` | `pay.ecommerce.combine_order` | `PartnerCombineOrderAPI(client).native` |
| `v3.partner.ecommerce.combineTransactions.get` | `combine_transactions.ecommerce` | `pay.ecommerce.combine_order` | `PartnerCombineOrderAPI(client).query` |
| `v3.partner.ecommerce.balances.get` | `merchant.fund.balance.get` | `pay.ecommerce.fund` | `PartnerFundAPI(client).query_platform_balance` |
| `v3.partner.ecommerce.balances.dayEnd` | `merchant.fund.day_end_balance` | `pay.ecommerce.fund` | `PartnerFundAPI(client).query_platform_day_end_balance` |
| `v3.partner.ecommerce.balances.subMerchants.get` | `ecommerce.fund.balance.get` | `pay.ecommerce.fund` | `PartnerFundAPI(client).query_sub_merchant_balance` |
| `v3.partner.ecommerce.balances.subMerchants.dayEnd` | `ecommerce.fund.end_day_balance` | `pay.ecommerce.fund` | `PartnerFundAPI(client).query_sub_merchant_day_end_balance` |
| `v3.partner.ecommerce.legacyCancellations.create` | `ecommerce.account.cancel_applications.create` | `pay.ecommerce.legacy.cancellation` | `PartnerCancellationAPI(client).create` |
| `v3.partner.ecommerce.legacyCancellations.get` | `ecommerce.account.cancel_applications.get` | `pay.ecommerce.legacy.cancellation` | `PartnerCancellationAPI(client).query` |
| `v3.partner.ecommerce.legacyCancellations.upload` | `ecommerce.account.cancel_applications.media` | `pay.ecommerce.legacy.cancellation` | `PartnerCancellationAPI(client).upload` |
| `v3.partner.ecommerce.legacyCancellations.withdrawals.create` | `mch_operate.risk.withdrawl_apply.create` | `pay.ecommerce.legacy.withdrawal` | `PartnerWithdrawalAPI(client).create` |
| `v3.partner.ecommerce.legacyCancellations.withdrawals.getByOutRequestNo` | `mch_operate.risk.withdrawl_apply.get` | `pay.ecommerce.legacy.withdrawal` | `PartnerWithdrawalAPI(client).query` |
| `v3.partner.ecommerce.legacyCancellations.withdrawals.getByApplymentId` | `mch_operate.risk.withdrawl_apply.get` | `pay.ecommerce.legacy.withdrawal` | `PartnerWithdrawalAPI(client).query` |
| `v3.partner.ecommerce.applications.create` | `ecommerce.applyments.create` | `pay.ecommerce.merchant` | `PartnerMerchantAPI(client).apply` |
| `v3.partner.ecommerce.subjects.listSubMerchants` | `ecommerce.subject_sub_merchants` | `pay.ecommerce.merchant` | `PartnerMerchantAPI(client).list_by_subject` |
| `v3.partner.ecommerce.applications.getByOutRequestNo` | `ecommerce.applyments.get` | `pay.ecommerce.merchant` | `PartnerMerchantAPI(client).query_application` |
| `v3.partner.ecommerce.applications.getByApplymentId` | `ecommerce.applyments.get` | `pay.ecommerce.merchant` | `PartnerMerchantAPI(client).query_application` |
| `v3.partner.ecommerce.applications.revokeByOutRequestNo` | `ecommerce.applyments.revoke` | `pay.ecommerce.merchant` | `PartnerMerchantAPI(client).revoke_application` |
| `v3.partner.ecommerce.applications.revokeByApplymentId` | `ecommerce.applyments.revoke` | `pay.ecommerce.merchant` | `PartnerMerchantAPI(client).revoke_application` |
| `v3.partner.ecommerce.transaction.app` | `pay.partner.transactions.ecommerce.app` | `pay.ecommerce.order` | `PartnerOrderAPI(client).app` |
| `v3.partner.ecommerce.transactions.close` | `pay.partner.transactions.ecommerce.close` | `pay.ecommerce.order` | `PartnerOrderAPI(client).close` |
| `v3.partner.ecommerce.transaction.h5` | `pay.partner.transactions.ecommerce.h5` | `pay.ecommerce.order` | `PartnerOrderAPI(client).h5` |
| `v3.partner.ecommerce.transaction.jsapi` | `pay.partner.transactions.ecommerce.jsapi` | `pay.ecommerce.order` | `PartnerOrderAPI(client).jsapi` |
| `v3.partner.ecommerce.transaction.native` | `pay.partner.transactions.ecommerce.native` | `pay.ecommerce.order` | `PartnerOrderAPI(client).native` |
| `v3.partner.ecommerce.transactions.getByTransactionId` | `pay.partner.transactions.ecommerce` | `pay.ecommerce.order` | `PartnerOrderAPI(client).query` |
| `v3.partner.ecommerce.transactions.getByOutTradeNo` | `pay.partner.transactions.ecommerce` | `pay.ecommerce.order` | `PartnerOrderAPI(client).query` |
| `v3.partner.ecommerce.profitSharing.receivers.add` | `ecommerce.profit_sharing.receivers.add` | `pay.ecommerce.profit_sharing` | `PartnerProfitSharingAPI(client).add_receiver` |
| `v3.partner.ecommerce.profitSharing.create` | `ecommerce.profit_sharing.orders.create` | `pay.ecommerce.profit_sharing` | `PartnerProfitSharingAPI(client).create` |
| `v3.partner.ecommerce.profitSharing.returns.create` | `ecommerce.profit_sharing.return_orders.create` | `pay.ecommerce.profit_sharing` | `PartnerProfitSharingAPI(client).create_return` |
| `v3.partner.ecommerce.profitSharing.receivers.delete` | `ecommerce.profit_sharing.receivers.delete` | `pay.ecommerce.profit_sharing` | `PartnerProfitSharingAPI(client).delete_receiver` |
| `v3.partner.ecommerce.profitSharing.get` | `ecommerce.profit_sharing.orders.get` | `pay.ecommerce.profit_sharing` | `PartnerProfitSharingAPI(client).query` |
| `v3.partner.ecommerce.profitSharing.remaining` | `ecommerce.profit_sharing.orders.amounts` | `pay.ecommerce.profit_sharing` | `PartnerProfitSharingAPI(client).query_remaining_amount` |
| `v3.partner.ecommerce.profitSharing.returns.get` | `ecommerce.profit_sharing.return_orders.get` | `pay.ecommerce.profit_sharing` | `PartnerProfitSharingAPI(client).query_return` |
| `v3.partner.ecommerce.profitSharing.unfreeze` | `ecommerce.profit_sharing.finish_order` | `pay.ecommerce.profit_sharing` | `PartnerProfitSharingAPI(client).unfreeze` |
| `v3.partner.ecommerce.refunds.applyAbnormal` | `ecommerce.refunds.apply_abnormal_refund` | `pay.ecommerce.refund` | `PartnerRefundAPI(client).apply_abnormal` |
| `v3.partner.ecommerce.refunds.create` | `ecommerce.refunds.apply` | `pay.ecommerce.refund` | `PartnerRefundAPI(client).create` |
| `v3.partner.ecommerce.refunds.getByRefundId` | `ecommerce.refunds.get` | `pay.ecommerce.refund` | `PartnerRefundAPI(client).query` |
| `v3.partner.ecommerce.refunds.getByOutRefundNo` | `ecommerce.refunds.get` | `pay.ecommerce.refund` | `PartnerRefundAPI(client).query` |
| `v3.partner.ecommerce.refunds.getReturnAdvance` | `ecommerce.refunds.return_advance.get` | `pay.ecommerce.refund` | `PartnerRefundAPI(client).query_return_advance` |
| `v3.partner.ecommerce.refunds.returnAdvance` | `ecommerce.refunds.return_advance.create` | `pay.ecommerce.refund` | `PartnerRefundAPI(client).return_advance` |
| `v3.partner.ecommerce.subsidies.cancel` | `ecommerce.subsidies.cancel` | `pay.ecommerce.subsidy` | `PartnerSubsidyAPI(client).cancel` |
| `v3.partner.ecommerce.subsidies.create` | `ecommerce.subsidies.create` | `pay.ecommerce.subsidy` | `PartnerSubsidyAPI(client).create` |
| `v3.partner.ecommerce.subsidies.return` | `ecommerce.subsidies.return_` | `pay.ecommerce.subsidy` | `PartnerSubsidyAPI(client).return_` |
| `v3.partner.ecommerce.bills.withdrawalExceptions` | `merchant.fund.withdraw.bill_type` | `pay.ecommerce.withdrawal` | `PartnerWithdrawalAPI(client).apply_exception_file` |
| `v3.partner.ecommerce.withdrawals.dayEnd.create` | `plat_solution.ecommerce.withdraw.day_end_balance_withdraw.create` | `pay.ecommerce.withdrawal` | `PartnerWithdrawalAPI(client).create_day_end` |
| `v3.partner.ecommerce.withdrawals.create` | `merchant.fund.withdraw.create` | `pay.ecommerce.withdrawal` | `PartnerWithdrawalAPI(client).create_platform` |
| `v3.partner.ecommerce.withdrawals.subMerchants.create` | `ecommerce.fund.withdraw.create` | `pay.ecommerce.withdrawal` | `PartnerWithdrawalAPI(client).create_sub_merchant` |
| `v3.partner.ecommerce.withdrawals.dayEnd.get` | `plat_solution.ecommerce.withdraw.day_end_balance_withdraw.get` | `pay.ecommerce.withdrawal` | `PartnerWithdrawalAPI(client).query_day_end` |
| `v3.partner.ecommerce.withdrawals.getByOutRequestNo` | `merchant.fund.withdraw.get` | `pay.ecommerce.withdrawal` | `PartnerWithdrawalAPI(client).query_platform` |
| `v3.partner.ecommerce.withdrawals.getByWithdrawId` | `merchant.fund.withdraw.get` | `pay.ecommerce.withdrawal` | `PartnerWithdrawalAPI(client).query_platform` |
| `v3.partner.ecommerce.withdrawals.subMerchants.getByOutRequestNo` | `ecommerce.fund.withdraw.get` | `pay.ecommerce.withdrawal` | `PartnerWithdrawalAPI(client).query_sub_merchant` |
| `v3.partner.ecommerce.withdrawals.subMerchants.getByWithdrawId` | `ecommerce.fund.withdraw.get` | `pay.ecommerce.withdrawal` | `PartnerWithdrawalAPI(client).query_sub_merchant` |
| `v3.mobilePlus.contracts.presign` | `mobile_plus.contract.presign` | `pay.mobile_plus.contract` | `ContractAPI(client).presign` |
| `v3.mobilePlus.contracts.get` | `mobile_plus.contract.query_contract_by_contract_no` | `pay.mobile_plus.contract` | `ContractAPI(client).query_by_contract_no` |
| `v3.mobilePlus.contracts.getByOutContractNo` | `mobile_plus.contract.query_contract_by_out_contract_no` | `pay.mobile_plus.contract` | `ContractAPI(client).query_by_out_contract_no` |
| `v3.mobilePlus.contracts.terminate` | `mobile_plus.contract.terminate_contract` | `pay.mobile_plus.contract` | `ContractAPI(client).terminate` |
| `v3.partner.mobilePlus.contracts.presign` | `mobile_plus.contract.presign` | `pay.mobile_plus.contract` | `PartnerContractAPI(client).presign` |
| `v3.partner.mobilePlus.contracts.get` | `mobile_plus.contract.query_contract_by_contract_no` | `pay.mobile_plus.contract` | `PartnerContractAPI(client).query_by_contract_no` |
| `v3.partner.mobilePlus.contracts.getByOutContractNo` | `mobile_plus.contract.query_contract_by_out_contract_no` | `pay.mobile_plus.contract` | `PartnerContractAPI(client).query_by_out_contract_no` |
| `v3.partner.mobilePlus.contracts.terminate` | `mobile_plus.contract.terminate_contract` | `pay.mobile_plus.contract` | `PartnerContractAPI(client).terminate` |
| `v3.mobilePlus.orders.create` | `mobile_plus.orders.create` | `pay.mobile_plus.order` | `OrderAPI(client).create` |
| `v3.mobilePlus.orders.get` | `mobile_plus.orders.get` | `pay.mobile_plus.order` | `OrderAPI(client).query` |
| `v3.partner.mobilePlus.orders.create` | `mobile_plus.orders.create` | `pay.mobile_plus.order` | `PartnerOrderAPI(client).create` |
| `v3.partner.mobilePlus.orders.get` | `mobile_plus.orders.get` | `pay.mobile_plus.order` | `PartnerOrderAPI(client).query` |
| `v3.partner.mobilePlus.refunds.create` | `refund.domestic.refunds.mobile_plus.create` | `pay.mobile_plus.refund` | `PartnerRefundAPI(client).create` |
| `v3.partner.mobilePlus.refunds.get` | `refund.domestic.refunds.mobile_plus.get` | `pay.mobile_plus.refund` | `PartnerRefundAPI(client).query` |
| `v3.mobilePlus.refunds.create` | `refund.domestic.refunds.mobile_plus.create` | `pay.mobile_plus.refund` | `RefundAPI(client).create` |
| `v3.mobilePlus.refunds.get` | `refund.domestic.refunds.mobile_plus.get` | `pay.mobile_plus.refund` | `RefundAPI(client).query` |
| `v3.transaction.app` | `pay.transactions.app` | `pay.order` | `OrderAPI(client).app` |
| `v3.transactions.close` | `pay.transactions.close` | `pay.order` | `OrderAPI(client).close` |
| `v3.transaction.h5` | `pay.transactions.h5` | `pay.order` | `OrderAPI(client).h5` |
| `v3.transaction.jsapi` | `pay.transactions.jsapi` | `pay.order` | `OrderAPI(client).jsapi` |
| `v3.transaction.native` | `pay.transactions.native` | `pay.order` | `OrderAPI(client).native` |
| `v3.transactions.getByOutTradeNo` | `pay.transactions` | `pay.order` | `OrderAPI(client).query` |
| `v3.transactions.getByTransactionId` | `pay.transactions` | `pay.order` | `OrderAPI(client).query` |
| `v3.partner.transaction.app` | `pay.partner.transactions.app` | `pay.order` | `PartnerOrderAPI(client).app` |
| `v3.partner.transactions.close` | `pay.partner.transactions.close` | `pay.order` | `PartnerOrderAPI(client).close` |
| `v3.partner.transaction.h5` | `pay.partner.transactions.h5` | `pay.order` | `PartnerOrderAPI(client).h5` |
| `v3.partner.transaction.jsapi` | `pay.partner.transactions.jsapi` | `pay.order` | `PartnerOrderAPI(client).jsapi` |
| `v3.partner.transaction.native` | `pay.partner.transactions.native` | `pay.order` | `PartnerOrderAPI(client).native` |
| `v3.partner.transactions.getByOutTradeNo` | `pay.partner.transactions` | `pay.order` | `PartnerOrderAPI(client).query` |
| `v3.partner.transactions.getByTransactionId` | `pay.partner.transactions` | `pay.order` | `PartnerOrderAPI(client).query` |
| `v3.papay.notify` | `papay.contracts.notify` | `pay.papay.contract` | `ContractAPI(client).notify` |
| `v3.partner.refunds.applyAbnormal` | `refund.domestic.refunds.apply_abnormal_refund` | `pay.refund` | `PartnerRefundAPI(client).apply_abnormal` |
| `v3.partner.refunds.create` | `refund.domestic.refunds.create` | `pay.refund` | `PartnerRefundAPI(client).create` |
| `v3.partner.refunds.get` | `refund.domestic.refunds.get` | `pay.refund` | `PartnerRefundAPI(client).query` |
| `v3.refunds.applyAbnormal` | `refund.domestic.refunds.apply_abnormal_refund` | `pay.refund` | `RefundAPI(client).apply_abnormal` |
| `v3.refunds.create` | `refund.domestic.refunds.create` | `pay.refund` | `RefundAPI(client).create` |
| `v3.refunds.get` | `refund.domestic.refunds.get` | `pay.refund` | `RefundAPI(client).query` |
| `v3.payScore.orders.cancel` | `pay_score.service_order.cancel` | `pay.score.order` | `OrderAPI(client).cancel` |
| `v3.payScore.orders.complete` | `pay_score.service_order.complete` | `pay.score.order` | `OrderAPI(client).complete` |
| `v3.payScore.orders.create` | `pay_score.service_order.create` | `pay.score.order` | `OrderAPI(client).create` |
| `v3.payScore.orders.modify` | `pay_score.service_order.modify` | `pay.score.order` | `OrderAPI(client).modify` |
| `v3.payScore.orders.get` | `pay_score.service_order.get` | `pay.score.order` | `OrderAPI(client).query` |
| `v3.payScore.orders.sync` | `pay_score.service_order.sync` | `pay.score.order` | `OrderAPI(client).sync` |
| `v3.partner.payScore.orders.cancel` | `pay_score.partner.service_order.cancel` | `pay.score.order` | `PartnerOrderAPI(client).cancel` |
| `v3.partner.payScore.orders.complete` | `pay_score.partner.service_order.complete` | `pay.score.order` | `PartnerOrderAPI(client).complete` |
| `v3.partner.payScore.orders.create` | `pay_score.partner.service_order.create` | `pay.score.order` | `PartnerOrderAPI(client).create` |
| `v3.partner.payScore.orders.modify` | `pay_score.partner.service_order.modify` | `pay.score.order` | `PartnerOrderAPI(client).modify` |
| `v3.partner.payScore.orders.get` | `pay_score.partner.service_order.get` | `pay.score.order` | `PartnerOrderAPI(client).query` |
| `v3.partner.payScore.orders.sync` | `pay_score.partner.service_order.sync` | `pay.score.order` | `PartnerOrderAPI(client).sync` |
| `v3.parking.orders.create` | `vehicle.transactions.parking` | `pay.score.parking.order` | `OrderAPI(client).create` |
| `v3.parking.orders.get` | `vehicle.transactions.get` | `pay.score.parking.order` | `OrderAPI(client).query` |
| `v3.partner.parking.orders.create` | `vehicle.transactions.parking` | `pay.score.parking.order` | `PartnerOrderAPI(client).create` |
| `v3.partner.parking.orders.get` | `vehicle.transactions.get` | `pay.score.parking.order` | `PartnerOrderAPI(client).query` |
| `v3.partner.parking.refunds.create` | `refund.domestic.refunds.parking.create` | `pay.score.parking.refund` | `PartnerRefundAPI(client).create` |
| `v3.partner.parking.refunds.get` | `refund.domestic.refunds.parking.get` | `pay.score.parking.refund` | `PartnerRefundAPI(client).query` |
| `v3.parking.refunds.create` | `refund.domestic.refunds.parking.create` | `pay.score.parking.refund` | `RefundAPI(client).create` |
| `v3.parking.refunds.get` | `refund.domestic.refunds.parking.get` | `pay.score.parking.refund` | `RefundAPI(client).query` |
| `v3.partner.parking.entries.create` | `vehicle.parking.parkings.create` | `pay.score.parking.service` | `PartnerServiceAPI(client).enter` |
| `v3.partner.parking.services.find` | `vehicle.parking.services.find` | `pay.score.parking.service` | `PartnerServiceAPI(client).query` |
| `v3.parking.entries.create` | `vehicle.parking.parkings.create` | `pay.score.parking.service` | `ServiceAPI(client).enter` |
| `v3.parking.services.find` | `vehicle.parking.services.find` | `pay.score.parking.service` | `ServiceAPI(client).query` |
| `v3.partner.payScore.refunds.create` | `refund.domestic.refunds.pay_score.create` | `pay.score.refund` | `PartnerRefundAPI(client).create` |
| `v3.partner.payScore.refunds.get` | `refund.domestic.refunds.pay_score.get` | `pay.score.refund` | `PartnerRefundAPI(client).query` |
| `v3.payScore.refunds.create` | `refund.domestic.refunds.pay_score.create` | `pay.score.refund` | `RefundAPI(client).create` |
| `v3.payScore.refunds.get` | `refund.domestic.refunds.pay_score.get` | `pay.score.refund` | `RefundAPI(client).query` |
| `v3.bills.profitSharing` | `profit_sharing.bills` | `profit_sharing.bill` | `BillAPI(client).apply` |
| `v3.partner.bills.profitSharing` | `profit_sharing.bills` | `profit_sharing.bill` | `PartnerBillAPI(client).apply` |
| `v3.profitSharing.create` | `profit_sharing.orders.create` | `profit_sharing.order` | `OrderAPI(client).create` |
| `v3.profitSharing.get` | `profit_sharing.orders.get` | `profit_sharing.order` | `OrderAPI(client).query` |
| `v3.profitSharing.remaining` | `profit_sharing.transactions.amounts` | `profit_sharing.order` | `OrderAPI(client).query_remaining_amount` |
| `v3.profitSharing.unfreeze` | `profit_sharing.orders.unfreeze` | `profit_sharing.order` | `OrderAPI(client).unfreeze` |
| `v3.partner.profitSharing.create` | `profit_sharing.orders.create` | `profit_sharing.order` | `PartnerOrderAPI(client).create` |
| `v3.partner.profitSharing.get` | `profit_sharing.orders.get` | `profit_sharing.order` | `PartnerOrderAPI(client).query` |
| `v3.partner.profitSharing.maxRatio` | `profit_sharing.merchant_configs` | `profit_sharing.order` | `PartnerOrderAPI(client).query_merchant_config` |
| `v3.partner.profitSharing.remaining` | `profit_sharing.transactions.amounts` | `profit_sharing.order` | `PartnerOrderAPI(client).query_remaining_amount` |
| `v3.partner.profitSharing.unfreeze` | `profit_sharing.orders.unfreeze` | `profit_sharing.order` | `PartnerOrderAPI(client).unfreeze` |
| `v3.partner.profitSharing.receivers.add` | `profit_sharing.receivers.add` | `profit_sharing.receiver` | `PartnerReceiverAPI(client).add` |
| `v3.partner.profitSharing.receivers.delete` | `profit_sharing.receivers.delete` | `profit_sharing.receiver` | `PartnerReceiverAPI(client).delete` |
| `v3.profitSharing.receivers.add` | `profit_sharing.receivers.add` | `profit_sharing.receiver` | `ReceiverAPI(client).add` |
| `v3.profitSharing.receivers.delete` | `profit_sharing.receivers.delete` | `profit_sharing.receiver` | `ReceiverAPI(client).delete` |
| `v3.partner.profitSharing.returns.create` | `profit_sharing.return_orders.create` | `profit_sharing.return_order` | `PartnerReturnOrderAPI(client).create` |
| `v3.partner.profitSharing.returns.get` | `profit_sharing.return_orders.get` | `profit_sharing.return_order` | `PartnerReturnOrderAPI(client).query` |
| `v3.profitSharing.returns.create` | `profit_sharing.return_orders.create` | `profit_sharing.return_order` | `ReturnOrderAPI(client).create` |
| `v3.profitSharing.returns.get` | `profit_sharing.return_orders.get` | `profit_sharing.return_order` | `ReturnOrderAPI(client).query` |
| `v3.partner.security.echo` | `security.echo` | `security.platform` | `PartnerPlatformAPI(client).echo` |
| `v3.partner.certificates.list` | `certificates.list` | `security.platform` | `PartnerPlatformAPI(client).list_certificates` |
| `v3.security.echo` | `security.echo` | `security.platform` | `PlatformAPI(client).echo` |
| `v3.certificates.list` | `certificates.list` | `security.platform` | `PlatformAPI(client).list_certificates` |
| `v3.transfers.authorizations.close` | `fund_app.mch_transfer.user_confirm_authorization.close` | `transfer.authorization` | `AuthorizationAPI(client).close` |
| `v3.transfers.authorizations.create` | `fund_app.mch_transfer.user_confirm_authorization.create` | `transfer.authorization` | `AuthorizationAPI(client).create` |
| `v3.transfers.authorizations.get` | `fund_app.mch_transfer.user_confirm_authorization.get` | `transfer.authorization` | `AuthorizationAPI(client).query` |
| `v3.transferBatches.create` | `transfer.batches.create` | `transfer.batch.batch` | `BatchAPI(client).create` |
| `v3.transferBatches.getByBatchId` | `transfer.batches.get` | `transfer.batch.batch` | `BatchAPI(client).query` |
| `v3.transferBatches.getByOutBatchNo` | `transfer.batches.get` | `transfer.batch.batch` | `BatchAPI(client).query` |
| `v3.transferBatches.getDetailByBatchId` | `transfer.batches.details.get` | `transfer.batch.batch` | `BatchAPI(client).query_detail` |
| `v3.transferBatches.getDetailByOutBatchNo` | `transfer.batches.details.get` | `transfer.batch.batch` | `BatchAPI(client).query_detail` |
| `v3.transferBatches.receipts.apply` | `transfer.bill_receipt.apply` | `transfer.batch.receipt` | `ReceiptAPI(client).apply` |
| `v3.transferBatches.receipts.applyDetail` | `transfer_detail.electronic_receipts.apply` | `transfer.batch.receipt` | `ReceiptAPI(client).apply_detail` |
| `v3.transferBatches.receipts.get` | `transfer.bill_receipt.get` | `transfer.batch.receipt` | `ReceiptAPI(client).query` |
| `v3.transferBatches.receipts.getDetail` | `transfer_detail.electronic_receipts.get` | `transfer.batch.receipt` | `ReceiptAPI(client).query_detail` |
| `v3.transfers.cancel` | `fund_app.mch_transfer.transfer_bills.cancel` | `transfer.order` | `OrderAPI(client).cancel` |
| `v3.transfers.create` | `fund_app.mch_transfer.transfer_bills.create` | `transfer.order` | `OrderAPI(client).create` |
| `v3.transfers.createWithAuthorization` | `fund_app.mch_transfer.transfer_bills.pre_transfer_with_authorization` | `transfer.order` | `OrderAPI(client).pre_transfer_with_authorization` |
| `v3.transfers.getByOutBillNo` | `fund_app.mch_transfer.transfer_bills.get` | `transfer.order` | `OrderAPI(client).query` |
| `v3.transfers.getByTransferBillNo` | `fund_app.mch_transfer.transfer_bills.get` | `transfer.order` | `OrderAPI(client).query` |
| `v3.transfers.createAuthorized` | `fund_app.mch_transfer.transfer_bills.transfer` | `transfer.order` | `OrderAPI(client).transfer` |
| `v3.transfers.receipts.applyByOutBillNo` | `fund_app.mch_transfer.elec_sign.apply` | `transfer.receipt` | `ReceiptAPI(client).apply` |
| `v3.transfers.receipts.applyByTransferBillNo` | `fund_app.mch_transfer.elec_sign.apply` | `transfer.receipt` | `ReceiptAPI(client).apply` |
| `v3.transfers.receipts.getByOutBillNo` | `fund_app.mch_transfer.elec_sign.get` | `transfer.receipt` | `ReceiptAPI(client).query` |
| `v3.transfers.receipts.getByTransferBillNo` | `fund_app.mch_transfer.elec_sign.get` | `transfer.receipt` | `ReceiptAPI(client).query` |

## V3 文件和其他本地能力

原先的 `client.download.to_file` 按签发文件的产品改用对应实体的 `download_to_file`。文件授权保存在客户端中，可新建同客户端的实体，仍须传入原始结果。发票只支持下载字节。`client.frontend` 保持本地签名，独立回调解析器和辅助函数的入口保留。

| 角色 | 旧资源下载与原独立入口 | 模块 | 新调用 |
| --- | --- | --- | --- |
| 普通商户 | `bill.download`、`download.bill` | `pay.bill` | `BillAPI(client).download` |
| 普通商户 | `bill.download_to_file`、`download.to_file` | `pay.bill` | `BillAPI(client).download_to_file` |
| 合作伙伴 | `bill.download`、`download.bill` | `pay.bill` | `PartnerBillAPI(client).download` |
| 合作伙伴 | `bill.download_to_file`、`download.to_file` | `pay.bill` | `PartnerBillAPI(client).download_to_file` |
| 合作伙伴 | `ecommerce.bill.download`、`download.ecommerce_bill` | `pay.ecommerce.bill` | `PartnerBillAPI(client).download` |
| 合作伙伴 | `ecommerce.bill.download_to_file`、`download.to_file` | `pay.ecommerce.bill` | `PartnerBillAPI(client).download_to_file` |
| 普通商户 | `marketing.favor.stocks.download`、`download.favor_flow` | `marketing.favor.stock` | `StockAPI(client).download` |
| 普通商户 | `marketing.favor.stocks.download_to_file`、`download.to_file` | `marketing.favor.stock` | `StockAPI(client).download_to_file` |
| 合作伙伴 | `marketing.favor.stocks.download`、`download.favor_flow` | `marketing.favor.stock` | `PartnerStockAPI(client).download` |
| 合作伙伴 | `marketing.favor.stocks.download_to_file`、`download.to_file` | `marketing.favor.stock` | `PartnerStockAPI(client).download_to_file` |
| 普通商户 | `fund_app.mch_transfer.elec_sign.download`、`download.receipt` | `transfer.receipt` | `ReceiptAPI(client).download` |
| 普通商户 | `fund_app.mch_transfer.elec_sign.download_to_file`、`download.to_file` | `transfer.receipt` | `ReceiptAPI(client).download_to_file` |
| 普通商户 | `transfer.bill_receipt.download`、`download.batch_receipt` | `transfer.batch.receipt` | `ReceiptAPI(client).download` |
| 普通商户 | `transfer.bill_receipt.download_to_file`、`download.to_file` | `transfer.batch.receipt` | `ReceiptAPI(client).download_to_file` |
| 合作伙伴 | `new_tax_control_fapiao.fapiao_applications.fapiao_files.download`、`download.invoice` | `invoice.file` | `PartnerFileAPI(client).download` |

银行和支付机构取得已验签的医保下单结果后，使用 `client.frontend.medical_payment(order, channel="miniapp")`。该方法也适用于直连和普通服务商。普通支付的 `client.frontend.payment` 仍受原产品权限限制。

## V2 正式与仿真

原有 41 个正式操作和 4 个仿真操作保留原名。新增代扣查单、申请退款和退款查询后，共有 44 个正式操作。32 个服务商入口使用各自的专页和权限，以角色加原操作名标识。服务商列中的旧入口标明原操作的归属，旧版未必能以服务商身份调用。现在按契约传 `sub_mch_id`。仿真按表中初始化入口获取密钥后，才能调用其余三个仿真方法。

原先通过普通支付入口查询或退款的委托代扣订单，改用以下 `papay` 模块，保留原始单号。普通支付继续使用 `pay` 模块。两个产品共用微信支付请求路径，各自校验单号和签名。

| 角色 | 原操作名 | 旧入口 | 模块 | 新调用 |
| --- | --- | --- | --- | --- |
| merchant | `cgiBin.mch.customs.customDeclareOrder` | `cgi_bin.mch.customs.custom_declare_order` | `customs.declaration` | `DeclarationAPI(client).create` |
| merchant | `cgiBin.mch.customs.customDeclareQuery` | `cgi_bin.mch.customs.custom_declare_query` | `customs.declaration` | `DeclarationAPI(client).query` |
| merchant | `cgiBin.mch.newCustoms.customDeclareRedeclare` | `cgi_bin.mch.new_customs.custom_declare_redeclare` | `customs.declaration` | `DeclarationAPI(client).redeclare` |
| partner | `mmpaymkttransfers.getHbInfo` | `mmpaymkttransfers.get_hb_info` | `marketing.red_packet` | `PartnerRedPacketAPI(client).query` |
| partner | `mmpaymkttransfers.sendRedPack` | `mmpaymkttransfers.send_red_pack` | `marketing.red_packet` | `PartnerRedPacketAPI(client).send` |
| merchant | `mmpaymkttransfers.getHbInfo` | `mmpaymkttransfers.get_hb_info` | `marketing.red_packet` | `RedPacketAPI(client).query` |
| merchant | `mmpaymkttransfers.sendRedPack` | `mmpaymkttransfers.send_red_pack` | `marketing.red_packet` | `RedPacketAPI(client).send` |
| merchant | `mmpaymkttransfers.sendMiniProgramHb` | `mmpaymkttransfers.send_mini_program_hb` | `marketing.red_packet` | `RedPacketAPI(client).send_mini_program` |
| merchant | `papay.deleteContract` | `papay.delete_contract` | `papay.contract` | `ContractAPI(client).delete` |
| merchant | `papay.h5EntrustWeb` | `papay.h5_entrust_web` | `papay.contract` | `ContractAPI(client).h5_entrust_web` |
| merchant | `papay.preEntrustWeb` | `papay.pre_entrust_web` | `papay.contract` | `ContractAPI(client).pre_entrust_web` |
| merchant | `papay.queryContract` | `papay.query_contract` | `papay.contract` | `ContractAPI(client).query` |
| partner | `papay.deleteContract` | `papay.delete_contract` | `papay.contract` | `PartnerContractAPI(client).delete` |
| partner | `papay.h5EntrustWeb` | `papay.h5_entrust_web` | `papay.contract` | `PartnerContractAPI(client).h5_entrust_web` |
| partner | `papay.preEntrustWeb` | `papay.pre_entrust_web` | `papay.contract` | `PartnerContractAPI(client).pre_entrust_web` |
| partner | `papay.queryContract` | `papay.query_contract` | `papay.contract` | `PartnerContractAPI(client).query` |
| partner | `pay.papPayApply` | `pay.pap_pay_apply` | `papay.payment` | `PartnerPaymentAPI(client).apply` |
| merchant | `pay.papPayApply` | `pay.pap_pay_apply` | `papay.payment` | `PaymentAPI(client).apply` |
| merchant | `pay.contractOrder` | `pay.contract_order` | `papay.payment` | `PaymentAPI(client).contract_order` |
| merchant | `pay.downloadFundFlow` | `pay.download_fund_flow` | `pay.bill` | `BillAPI(client).download_fund_flow` |
| merchant | `pay.downloadBill` | `pay.download_bill` | `pay.bill` | `BillAPI(client).download_trade` |
| partner | `pay.downloadFundFlow` | `pay.download_fund_flow` | `pay.bill` | `PartnerBillAPI(client).download_fund_flow` |
| partner | `pay.downloadBill` | `pay.download_bill` | `pay.bill` | `PartnerBillAPI(client).download_trade` |
| merchant | `pay.closeOrder` | `pay.close_order` | `pay.order` | `OrderAPI(client).close` |
| merchant | `pay.unifiedOrder` | `pay.unified_order` | `pay.order` | `OrderAPI(client).create` |
| merchant | `pay.microPay` | `pay.micro_pay` | `pay.order` | `OrderAPI(client).micro_pay` |
| merchant | `papay.orderQuery` | `pay.order_query` | `papay.order` | `OrderAPI(client).query` |
| partner | `papay.orderQuery` | `pay.order_query` | `papay.order` | `PartnerOrderAPI(client).query` |
| merchant | `papay.refund` | `secapi.pay.refund` | `papay.refund` | `RefundAPI(client).create` |
| partner | `papay.refund` | `secapi.pay.refund` | `papay.refund` | `PartnerRefundAPI(client).create` |
| merchant | `papay.refundQuery` | `pay.refund_query` | `papay.refund` | `RefundAPI(client).query` |
| partner | `papay.refundQuery` | `pay.refund_query` | `papay.refund` | `PartnerRefundAPI(client).query` |
| merchant | `pay.orderQuery` | `pay.order_query` | `pay.order` | `OrderAPI(client).query` |
| merchant | `secapi.pay.reverse` | `secapi.pay.reverse` | `pay.order` | `OrderAPI(client).reverse` |
| partner | `pay.closeOrder` | `pay.close_order` | `pay.order` | `PartnerOrderAPI(client).close` |
| partner | `pay.unifiedOrder` | `pay.unified_order` | `pay.order` | `PartnerOrderAPI(client).create` |
| partner | `pay.microPay` | `pay.micro_pay` | `pay.order` | `PartnerOrderAPI(client).micro_pay` |
| partner | `pay.orderQuery` | `pay.order_query` | `pay.order` | `PartnerOrderAPI(client).query` |
| partner | `secapi.pay.reverse` | `secapi.pay.reverse` | `pay.order` | `PartnerOrderAPI(client).reverse` |
| partner | `secapi.pay.refund` | `secapi.pay.refund` | `pay.refund` | `PartnerRefundAPI(client).create` |
| partner | `pay.refundQuery` | `pay.refund_query` | `pay.refund` | `PartnerRefundAPI(client).query` |
| merchant | `secapi.pay.refund` | `secapi.pay.refund` | `pay.refund` | `RefundAPI(client).create` |
| merchant | `pay.refundQuery` | `pay.refund_query` | `pay.refund` | `RefundAPI(client).query` |
| partner | `tools.authCodeToOpenId` | `tools.auth_code_to_open_id` | `pay.tool` | `PartnerToolAPI(client).auth_code_to_open_id` |
| partner | `face.getWxPayFaceAuthInfo` | `face.get_wx_pay_face_auth_info` | `pay.tool` | `PartnerToolAPI(client).face_auth_info` |
| partner | `payitil.report` | `payitil.report` | `pay.tool` | `PartnerToolAPI(client).report` |
| partner | `tools.shortUrl` | `tools.short_url` | `pay.tool` | `PartnerToolAPI(client).short_url` |
| merchant | `tools.authCodeToOpenId` | `tools.auth_code_to_open_id` | `pay.tool` | `ToolAPI(client).auth_code_to_open_id` |
| merchant | `face.getWxPayFaceAuthInfo` | `face.get_wx_pay_face_auth_info` | `pay.tool` | `ToolAPI(client).face_auth_info` |
| merchant | `payitil.report` | `payitil.report` | `pay.tool` | `ToolAPI(client).report` |
| merchant | `tools.shortUrl` | `tools.short_url` | `pay.tool` | `ToolAPI(client).short_url` |
| merchant | `secapi.pay.profitSharing` | `secapi.pay.profit_sharing` | `profit_sharing.order` | `OrderAPI(client).create` |
| merchant | `secapi.pay.multiProfitSharing` | `secapi.pay.multi_profit_sharing` | `profit_sharing.order` | `OrderAPI(client).create_multiple` |
| merchant | `secapi.pay.profitSharingFinish` | `secapi.pay.profit_sharing_finish` | `profit_sharing.order` | `OrderAPI(client).finish` |
| merchant | `pay.profitSharingQuery` | `pay.profit_sharing_query` | `profit_sharing.order` | `OrderAPI(client).query` |
| merchant | `pay.profitSharingOrderAmountQuery` | `pay.profit_sharing_order_amount_query` | `profit_sharing.order` | `OrderAPI(client).query_amount` |
| partner | `secapi.pay.profitSharing` | `secapi.pay.profit_sharing` | `profit_sharing.order` | `PartnerOrderAPI(client).create` |
| partner | `secapi.pay.multiProfitSharing` | `secapi.pay.multi_profit_sharing` | `profit_sharing.order` | `PartnerOrderAPI(client).create_multiple` |
| partner | `secapi.pay.profitSharingFinish` | `secapi.pay.profit_sharing_finish` | `profit_sharing.order` | `PartnerOrderAPI(client).finish` |
| partner | `pay.profitSharingQuery` | `pay.profit_sharing_query` | `profit_sharing.order` | `PartnerOrderAPI(client).query` |
| partner | `pay.profitSharingOrderAmountQuery` | `pay.profit_sharing_order_amount_query` | `profit_sharing.order` | `PartnerOrderAPI(client).query_amount` |
| partner | `pay.profitSharingAddReceiver` | `pay.profit_sharing_add_receiver` | `profit_sharing.receiver` | `PartnerReceiverAPI(client).add` |
| partner | `pay.profitSharingRemoveReceiver` | `pay.profit_sharing_remove_receiver` | `profit_sharing.receiver` | `PartnerReceiverAPI(client).remove` |
| merchant | `pay.profitSharingAddReceiver` | `pay.profit_sharing_add_receiver` | `profit_sharing.receiver` | `ReceiverAPI(client).add` |
| merchant | `pay.profitSharingRemoveReceiver` | `pay.profit_sharing_remove_receiver` | `profit_sharing.receiver` | `ReceiverAPI(client).remove` |
| partner | `secapi.pay.profitSharingReturn` | `secapi.pay.profit_sharing_return` | `profit_sharing.return_order` | `PartnerReturnOrderAPI(client).create` |
| partner | `pay.profitSharingReturnQuery` | `pay.profit_sharing_return_query` | `profit_sharing.return_order` | `PartnerReturnOrderAPI(client).query` |
| merchant | `secapi.pay.profitSharingReturn` | `secapi.pay.profit_sharing_return` | `profit_sharing.return_order` | `ReturnOrderAPI(client).create` |
| merchant | `pay.profitSharingReturnQuery` | `pay.profit_sharing_return_query` | `profit_sharing.return_order` | `ReturnOrderAPI(client).query` |
| sandbox | `xdc.apiV2Sandbox.pay.microPay` | `pay.micro_pay` | `sandbox.order` | `OrderAPI(client).micro_pay` |
| sandbox | `xdc.apiV2Sandbox.pay.orderQuery` | `pay.order_query` | `sandbox.order` | `OrderAPI(client).query` |
| sandbox | `xdc.apiV2Sandbox.secapi.pay.reverse` | `secapi.pay.reverse` | `sandbox.order` | `OrderAPI(client).reverse` |
| sandbox | `xdc.apiV2GetSignKey.sign.getSignKey` | `get_sign_key` | `sandbox.sign_key` | `SignKeyAPI(client).initialize` |
| merchant | `mmpaysptrans.payBank` | `mmpaysptrans.pay_bank` | `transfer.bank` | `BankAPI(client).create` |
| merchant | `risk.getPublicKey` | `risk.get_public_key` | `transfer.bank` | `BankAPI(client).get_public_key` |
| merchant | `mmpaysptrans.queryBank` | `mmpaysptrans.query_bank` | `transfer.bank` | `BankAPI(client).query` |
| merchant | `mmpaymkttransfers.promotion.payWwSpTrans2Pocket` | `mmpaymkttransfers.promotion.pay_ww_sp_trans2_pocket` | `work.payment` | `PaymentAPI(client).create` |
| merchant | `mmpaymkttransfers.promotion.queryWwSpTrans2Pocket` | `mmpaymkttransfers.promotion.query_ww_sp_trans2_pocket` | `work.payment` | `PaymentAPI(client).query` |
| merchant | `mmpaymkttransfers.queryWorkWxRedPack` | `mmpaymkttransfers.query_work_wx_red_pack` | `work.red_packet` | `RedPacketAPI(client).query` |
| merchant | `mmpaymkttransfers.sendWorkWxRedPack` | `mmpaymkttransfers.send_work_wx_red_pack` | `work.red_packet` | `RedPacketAPI(client).send` |

### V2 通知和调起

独立通知解析改用 `v2.Notifications(credentials=credentials)`。客户端上保留 `client.notifications.parse`。服务商绑定 `v2.PartnerClient` 后，支付、退款、签解约、扣费结果通知传入预期 `sub_mch_id`。普通商户不传子商户字段。服务商 APP 支付调起用 `partner.frontend.payment` 并指定子商户号，APP 预签约结果交给 `partner.frontend.papay.app` 并核对预期身份。

## x402

| 操作 | 旧入口 | 模块 | 新调用 |
| --- | --- | --- | --- |
| `x402.preorder` | `preorder` | `order` | `OrderAPI(client).preorder` |
| 本地交付 | `payment_required` | `order` | `OrderAPI(client).payment_required` |

预下单使用开发者凭据。交付只允许使用原客户端尚未交付且在有效期内的结果，同步与异步的交付方法均直接返回 HTTPX 响应。
