# Kiểm kê tác động: Imperial Diet, Imperial Grant (và quyết định P1–P6)

Ngày: 2026-12-29. Mốc đọc: `main` @ `d11bbcc`. Chỉ kiểm kê: chưa sửa bản dịch, chưa sửa glossary.

## 1. Quyết định (chủ dự án)

| Mục | English | Quyết định | Trạng thái | Ngữ cảnh áp dụng |
|---|---|---|---|---|
| P1 | Imperial Diet | Nghị viện Đế chế | Approved | Toàn hệ thống; thiết chế nghị viện của HRE |
| P2 | Imperial proposal | Đề xuất tại Nghị viện Đế chế | Approved | Đề xuất đang trình trước Nghị viện Đế chế |
| P3 | Imperial Authority | Uy quyền Đế chế | Approved | Đã có trong glossary; kiểm ngữ cảnh từng chuỗi |
| P4 | Imperial Grant | Trợ cấp Đế chế | Approved | Cơ chế trợ cấp của HRE |
| P5 | Empire | (giữ nguyên hiện trạng) | **Pending** | Không đặt quy tắc chung; đọc từng chuỗi |
| P6 | Imperial peace | Landfriede | Approved | Đã duyệt cho `hre_circles`; phạm vi ngoài tệp này: xem mục 4 |

Không đổi: Emperor = Hoàng đế; Imperial Crown = Hoàng miện; Imperial Circle = Đế khu.

P3, chuỗi `appoint_imperial_circle_leader_desc` (chắc chắn vừa): nguồn không có chuỗi chi phí hay chỉ số đi kèm. Không thấy gì trái với "Uy quyền Đế chế"; chưa kiểm được trong script game.

## 2. Số liệu

| Thuật ngữ | Tổng chuỗi nguồn | Đã đúng | Cần sửa | Chưa dịch |
|---|---|---|---|---|
| Imperial Diet | 68 | 22 | 12 | 34 |
| Imperial Grant (kể cả Imperial Circle Grant) | 9 | 0 | 5 | 4 |

Biến thể Imperial Diet đã dịch (34): Nghị viện Đế chế 22, Nghị hội Đế chế 11, Đế nghị hội 1.
Biến thể Imperial Grant đã dịch (5): Trợ cấp Hoàng gia 3, trợ cấp Đế quốc 2.

PR đang mở (#128, #132, #133, #136, #139, #140, #141, #143, #146): phần thêm mới không có biến thể Nghị viện/Nghị hội hay trợ cấp nói trên.

## 3. Khóa cần sửa theo quyết định đã duyệt (27)

| Tệp | Mục | Số khóa | Người làm |
|---|---|---|---|
| `events/hre_events_l_english.yml` | P1 | 11 | ChatGPT |
| `static_modifiers_l_english.yml` | P4 | 2 | ChatGPT |
| `modifier_types_l_english.yml` | P1 | 1 | **Chưa giao** |
| `hre_circles_l_english.yml` | P2 (6), P3 (2), P4 (3), P6 (2) | 13 | **Chưa giao** |

`hre_circles`:
- P2: `bribe_imperial_circle_effect_text`, `..._effect_text_past`, `approve_imperial_circle_proposal_effect_text`, `..._effect_text_past`, `oppose_imperial_circle_proposal_effect_text`, `..._effect_text_past`
- P3: `appoint_imperial_circle_leader_desc`, `INCOMING_OFFER_appeal_to_emperor`
- P4: `distribute_imperial_grant`, `..._effect_text`, `..._effect_text_past`
- P6: `hre_enforce_circle_landfriede`, `hre_enforce_circle_landfriede_desc`

## 4. Cần quyết thêm (chưa tính vào 27)

1. **P6 ngoài `hre_circles`:** `free_cities.13/14/15/17.desc` nguồn "imperial peace", đang dịch "hòa bình Đế quốc". Toàn repo (đã dịch 11): Landfriede 5, hòa bình Đế quốc 4, Hòa bình Đế chế 2.
2. **"Diet" rút gọn:** `hre.6.title`, `hre.7.title` ("Nghị hội Thường trực", trong khi thành tích dùng "Nghị viện thường trực"); `flavor_bav.28/29.historical_info` ("Nghị hội Regensburg"); `bribe_imperial_circle_act` ("Nghị viện của ta").
3. **Ngoài commission:** `HRE_IMPERIAL_AUTORHITY_BONUS` (`interfaces`) đang là "Tiền thưởng Quyền lực Hoàng gia", trái mục Imperial Authority đã duyệt. Khóa bản dịch cũ lệch chính tả so với nguồn nên chưa được áp dụng.

## 5. Glossary

| Mục | Trong glossary |
|---|---|
| Imperial Authority, Landfriede | Đã có |
| Imperial Diet, Imperial proposal, Imperial Grant, Imperial peace | **Chưa có** |
| Empire (Pending) | Không đổi mục hiện có |

Đề nghị thêm bốn dòng ở đầu đợt triển khai, trước khi dịch tiếp: 34 chuỗi Imperial Diet và 4 chuỗi Imperial Grant còn chưa dịch.

## 6. Danh sách chuỗi

### Imperial Diet (68)
| Tệp | Khóa | Nguồn (trích) | Đang dịch |
|---|---|---|---|
| `actions_l_english.yml` | `overrule_imperial_diet` | Overrule Imperial Diet | chưa dịch |
| `actions_l_english.yml` | `overrule_imperial_diet_desc` | The Imperial Diet may hold great political power within the [GetUniqueInternationalOrganiz… | chưa dịch |
| `alerts_l_english.yml` | `ALERT_IMPERIAL_DIET_IN_SESSION_TITLE` | Imperial Diet in Session | Nghị viện Đế chế đang họp |
| `country_interactions_l_english.yml` | `PROPOSE_petition_imperial_diet` | …like to petition the Imperial Diet?\n\n$INFO$ | chưa dịch |
| `events/DHE/flavor_hab_l_english.yml` | `flavor_hab.39.desc` | …dering summoning the Imperial Diet and appealing to the princes and cities of the [GetUniq… | chưa dịch |
| `events/DHE/flavor_hab_l_english.yml` | `flavor_hab.39.historical_info` | … Empire. At multiple Imperial Diets, such as those held in Frankfurt, Nuremberg, and Regen… | chưa dịch |
| `events/DHE/flavor_hab_l_english.yml` | `flavor_hab.1603.historical_info` | …Roman Empire. On the Imperial Diet of Augsburg of 1548, he enforced the Augsburg Interim o… | chưa dịch |
| `events/DHE/flavor_hab_l_english.yml` | `flavor_hab.1609.desc` | …ic')] faction in the Imperial Diet, our [ROOT.GetCountry.GetGovernment.GetEstateName('cler… | chưa dịch |
| `events/DHE/flavor_hab_l_english.yml` | `variable_hab_enable_recatholicization_tt` | …s been Backed in the Imperial Diet | chưa dịch |
| `events/expeditions/grand_tour_events_l_english.yml` | `grand_tour_events.20.desc` | …look modest, and the Imperial Diet meets often enough that the [target_location.GetRank.Ge… | chưa dịch |
| `events/hre_events_l_english.yml` | `hre.100.desc` | …oked.intro_desc$ The Imperial Diet has agreed to a motion to centralize foreign policy and… | …privilege_revoked.intro_desc$ Nghị hội Đế chế đã thông qua đề nghị tập trung hóa chính sác… |
| `events/hre_events_l_english.yml` | `hre.101.desc` | The Imperial Diet passed a reform and our rights to wage war within the [GetUniqueInternat… | Nghị hội Đế chế đã thông qua một cuộc cải cách, theo đó chúng ta không còn quyền tiến hành… |
| `events/hre_events_l_english.yml` | `hre.102.desc` | …oked.intro_desc$ The Imperial Diet has agreed to a motion to unite the disparate states of… | …privilege_revoked.intro_desc$ Nghị hội Đế chế đã thông qua đề nghị thống nhất các quốc gia… |
| `events/hre_events_l_english.yml` | `hre.103.desc` | The Imperial Diet passed a reform and our time as a state is no more. As our provinces pas… | Nghị hội Đế chế đã thông qua một cuộc cải cách, chấm dứt tư cách quốc gia của chúng ta. Kh… |
| `events/hre_events_l_english.yml` | `hre.104.desc` | …oked.intro_desc$ The Imperial Diet has agreed to limit the autonomy of any [ShowSpecialSta… | …privilege_revoked.intro_desc$ Nghị hội Đế chế đã thông qua đề nghị hạn chế quyền tự trị củ… |
| `events/hre_events_l_english.yml` | `hre.105.desc` | The Imperial Diet has passed a reform which has caused our autonomy as a [ShowSpecialStatu… | Nghị hội Đế chế đã thông qua một cuộc cải cách khiến quyền tự trị của chúng ta với tư cách… |
| `events/hre_events_l_english.yml` | `hre.106.desc` | …oked.intro_desc$ The Imperial Diet has agreed to limit the autonomy of any [ShowSpecialSta… | …privilege_revoked.intro_desc$ Nghị hội Đế chế đã thông qua đề nghị hạn chế quyền tự trị củ… |
| `events/hre_events_l_english.yml` | `hre.107.desc` | The Imperial Diet has passed a reform which has caused our autonomy as a [ShowSpecialStatu… | Nghị hội Đế chế đã thông qua một cuộc cải cách khiến quyền tự trị của chúng ta với tư cách… |
| `events/hre_events_l_english.yml` | `hre.6.desc` | The Imperial Diet of the [GetUniqueInternationalOrganization('hre').GetName] has passed a … | Nghị hội Đế chế của [GetUniqueInternationalOrganization('hre').GetName] đã thông qua đạo l… |
| `events/hre_events_l_english.yml` | `hre.7.desc` | … day henceforth, the Imperial Diet shall sit in continuous session in the [diet_location.G… | Kể từ hôm nay, Nghị hội Đế chế sẽ họp liên tục tại [diet_location.GetRank.GetName] của [di… |
| `events/hre_events_l_english.yml` | `hre.700.desc` | The Imperial Diet has convened and agreed upon a monumental change to the legislation of t… | Nghị hội Đế chế đã nhóm họp và nhất trí về một thay đổi trọng đại đối với luật pháp của [G… |
| `hints_l_english.yml` | `hint_hre_hint_text_4` | …o be voted on in the Imperial Diet, if the [ShowSpecialStatusName('emperor')] is able to p… | …y] nào để đưa ra bỏ phiếu tại Nghị viện Đế chế, nếu [ShowSpecialStatusName('emperor')] có … |
| `hints_l_english.yml` | `hint_hre_hint_text_5` | …liament_icon] #T The Imperial Diet:#!\n The Imperial Diet will activate on two occasions:\… | [parliament_icon] #T Nghị viện Đế chế:#!\n Nghị viện Đế chế sẽ kích hoạt trong hai trường … |
| `hre_circles_l_english.yml` | `HRE_CIRCLE_FORMATION_DESC` | The Imperial Diet is forming Imperial Circles. Each member must join a Circle before the d… | Nghị viện Đế chế đang thành lập các Đế khu. Mỗi thành viên phải gia nhập một Đế khu trước … |
| `hre_circles_l_english.yml` | `HRE_CIRCLE_TOTAL_VOTE_POWER` | The combined Imperial Diet vote power of this circle is #G +[InternationalOrganizationsVie… | Tổng sức mạnh phiếu bầu tại Nghị viện Đế chế của Đế khu này là #G +[InternationalOrganizat… |
| `hre_circles_l_english.yml` | `bribe_imperial_circle_desc` | … our proposal at the Imperial Diet. The Circle Leader receives the full base bribe, and ev… | … thuận cho đề xuất của ta tại Nghị viện Đế chế. Lãnh đạo Đế khu nhận toàn bộ khoản hối lộ … |
| `hre_circles_l_english.yml` | `bribe_imperial_circle_members_tt` | …ote\|e] in the active Imperial Diet proposal locked to the Emperor's pick. | … và có [vote\|e] trong đề xuất Nghị viện Đế chế đang thảo luận bị khóa theo lựa chọn của Ho… |
| `hre_circles_l_english.yml` | `approve_imperial_circle_proposal_desc` | …currently before the Imperial Diet. No payment is required, but the lock holds until the r… | …đề xuất hiện đang trình trước Nghị viện Đế chế. Không cần thanh toán, nhưng khóa sẽ kéo dà… |
| `hre_circles_l_english.yml` | `approve_imperial_circle_proposal_members_tt` | …ote\|e] in the active Imperial Diet proposal locked to the proposed policy. | …me] có [vote\|e] trong đề xuất Nghị viện Đế chế đang thảo luận bị khóa theo chính sách được… |
| `hre_circles_l_english.yml` | `oppose_imperial_circle_proposal_desc` | …currently before the Imperial Diet. Votes are locked to the current policy if one is on fi… | …đề xuất hiện đang trình trước Nghị viện Đế chế. Lá phiếu sẽ bị khóa theo chính sách hiện h… |
| `hre_circles_l_english.yml` | `oppose_imperial_circle_proposal_members_tt` | …ote\|e] in the active Imperial Diet proposal locked to the current policy, or to abstention… | …me] có [vote\|e] trong đề xuất Nghị viện Đế chế đang thảo luận bị khóa theo chính sách hiện… |
| `hre_circles_l_english.yml` | `petition_imperial_diet` | Petition the Imperial Diet | Kiến nghị Nghị viện Đế chế |
| `hre_circles_l_english.yml` | `petition_imperial_diet_desc` | …Leader, petition the Imperial Diet to address a grievance or request. | …ch Lãnh đạo Đế khu, kiến nghị Nghị viện Đế chế xem xét một bất bình hoặc yêu cầu. |
| `hre_circles_l_english.yml` | `petition_imperial_diet_act` | Petition the Imperial Diet. | Kiến nghị Nghị viện Đế chế. |
| `hre_circles_l_english.yml` | `petition_imperial_diet_effect_text` | …etName] petition the Imperial Diet. | …y('actor').GetName] kiến nghị Nghị viện Đế chế. |
| `hre_circles_l_english.yml` | `petition_imperial_diet_effect_text_past` | …Name] petitioned the Imperial Diet. | …actor').GetName] đã kiến nghị Nghị viện Đế chế. |
| `hre_circles_l_english.yml` | `INCOMING_OFFER_petition_imperial_diet` | …ion before us at the Imperial Diet, proposing [SCOPE.sPolicy('vote').GetName] within the [… | …ưa một kiến nghị trước ta tại Nghị viện Đế chế, đề xuất [SCOPE.sPolicy('vote').GetName] tr… |
| `hre_circles_l_english.yml` | `INCOMING_OFFER_TITLE_petition_imperial_diet` | Petition the Imperial Diet | Kiến nghị Nghị viện Đế chế |
| `hre_circles_l_english.yml` | `petition_imperial_diet_reject_effect_text` | …e]'s petition to the Imperial Diet. | …Country('actor').GetName] tại Nghị viện Đế chế. |
| `hre_circles_l_english.yml` | `petition_imperial_diet_reject_effect_text_past` | …e]'s petition to the Imperial Diet. | …Country('actor').GetName] tại Nghị viện Đế chế. |
| `hre_circles_l_english.yml` | `imperial_circles.2.desc` | In the recent Imperial Diet, our Circle has supported the proposed reform of the Imperial … | Tại Nghị viện Đế chế gần đây, Đế khu của ta đã ủng hộ đề xuất cải cách Hiến pháp Đế chế. S… |
| `hre_circles_l_english.yml` | `imperial_circles.20.desc` | …currently before the Imperial Diet. We have received [SCOPE.GetValue('received_bribe')\|0V]… | …đề xuất hiện đang trình trước Nghị viện Đế chế. Ta đã nhận [SCOPE.GetValue('received_bribe… |
| `international_organizations_l_english.yml` | `IMPERIAL_DIET` | Imperial Diet | chưa dịch |
| `international_organizations_l_english.yml` | `CALL_IMPERIAL_DIET_TO` | Call Imperial Diet to | chưa dịch |
| `international_organizations_l_english.yml` | `hre_early_imperial_diet` | Early Imperial Diet | chưa dịch |
| `international_organizations_l_english.yml` | `hre_bi_camerial_imperial_diet` | Bicameral Imperial Diet | chưa dịch |
| `international_organizations_l_english.yml` | `hre_tri_camerial_imperial_diet` | Tricameral Imperial Diet | chưa dịch |
| `international_organizations_l_english.yml` | `hre_tri_camerial_imperial_diet_desc` | …me('hre_tri_camerial_imperial_diet')], [ShowSpecialStatusNamePlural('free_city')] finally … | chưa dịch |
| `international_organizations_l_english.yml` | `IMPERIAL_CIRCLE_TT_FLAVOR` | …nd levies before the Imperial Diet. | chưa dịch |
| `international_organizations_l_english.yml` | `SUBTAB_IO_IMPERIAL_CIRCLES_DISABLED_TT_TEXT` | …hed')] policy in the Imperial Diet, which requires the [ShowPolicyName('golden_bull_policy… | chưa dịch |
| `laws_and_policies_l_english.yml` | `elector_council_policy_desc` | …tLeaderTitle] in the Imperial Diet if left unchallenged. This gives the Electors the de fa… | chưa dịch |
| `laws_and_policies_l_english.yml` | `free_city_law_desc` | …ey are usually where Imperial Diet meetings are held. | chưa dịch |
| `laws_and_policies_l_english.yml` | `imperial_diet_law` | Imperial Diet | chưa dịch |
| `laws_and_policies_l_english.yml` | `perpetual_diet_law_desc` | Previously, Imperial Diets convened irregularly in various cities across the [GetInternati… | chưa dịch |
| `laws_and_policies_l_english.yml` | `improved_imperial_authority_policy_desc` | …orce policies in the Imperial Diet for the betterment of the [GetUniqueInternationalOrgani… | chưa dịch |
| `laws_and_policies_l_english.yml` | `holy_roman_figurehead_policy_desc` | … in the hands of the Imperial Diet and the [ShowSpecialStatusNamePlural('elector')]. | chưa dịch |
| `messages_l_english.yml` | `PERFORM_overrule_imperial_diet_ACTION_SETUP` | …mperor overrules the Imperial Diet. | chưa dịch |
| `messages_l_english.yml` | `PERFORM_overrule_imperial_diet_ACTION_TITLE` | …).GetName] Overrules Imperial Diet! | chưa dịch |
| `messages_l_english.yml` | `WE_PERFORM_petition_imperial_diet_ACTION_SETUP` | When we petition the Imperial Diet to address a grievance or request. | chưa dịch |
| `messages_l_english.yml` | `WE_PERFORM_petition_imperial_diet_ACTION_TITLE` | Petition Sent to Imperial Diet | chưa dịch |
| `messages_l_english.yml` | `WE_PERFORM_petition_imperial_diet_ACTION_EFFECTS` | … have petitioned the Imperial Diet. | chưa dịch |
| `messages_l_english.yml` | `WE_PERFORM_petition_imperial_diet_ACTION_LOG` | We petitioned the Imperial Diet | chưa dịch |
| `messages_l_english.yml` | `ACTION_bribe_imperial_circle_PERFORMED_ON_US_TARGET_SETUP` | …ip our circle for an Imperial Diet proposal. | chưa dịch |
| `messages_l_english.yml` | `ACTION_bribe_imperial_circle_PERFORMED_ON_US_TARGET_EFFECTS` | … circle, to back the imperial Diet proposal. Our votes are locked until the resolution clo… | chưa dịch |
| `messages_l_english.yml` | `ACTION_petition_imperial_diet_PERFORMED_ON_US_EFFECTS` | …] has petitioned the Imperial Diet. | chưa dịch |
| `modifier_types_l_english.yml` | `MODIFIER_TYPE_NAME_allow_overrule_imperial_diet` | Can Overrule the Imperial Diet | Được bác bỏ Đế nghị hội |
| `opinions_l_english.yml` | `opinion_overruled_imperial_diet` | Overruled the Imperial Diet | chưa dịch |
| `parliament_l_english.yml` | `hre_force_emperor_to_abdicate_desc` | …as insufficient. The Imperial Diet has been called to discuss the future of the leadership… | chưa dịch |

### Imperial Grant (9)
| Tệp | Khóa | Nguồn (trích) | Đang dịch |
|---|---|---|---|
| `hre_circles_l_english.yml` | `distribute_imperial_grant` | Distribute Imperial Grant | Phân phát Trợ cấp Hoàng gia |
| `hre_circles_l_english.yml` | `distribute_imperial_grant_effect_text` | …tName] distribute an Imperial Grant to their circle. | …y('actor').GetName] phân phát Trợ cấp Hoàng gia cho Đế khu của họ. |
| `hre_circles_l_english.yml` | `distribute_imperial_grant_effect_text_past` | …Name] distributed an Imperial Grant to their circle. | …actor').GetName] đã phân phát Trợ cấp Hoàng gia cho Đế khu của họ. |
| `messages_l_english.yml` | `WE_PERFORM_distribute_imperial_grant_ACTION_TITLE` | Imperial Grant Distributed | chưa dịch |
| `messages_l_english.yml` | `WE_PERFORM_distribute_imperial_grant_ACTION_LOG` | We distributed an Imperial Grant to our circle | chưa dịch |
| `messages_l_english.yml` | `ACTION_distribute_imperial_grant_PERFORMED_ON_US_TITLE` | Imperial Grant Received | chưa dịch |
| `opinions_l_english.yml` | `opinion_received_imperial_grant` | Received Imperial Grant | chưa dịch |
| `static_modifiers_l_english.yml` | `STATIC_MODIFIER_NAME_received_imperial_circle_grant` | Received Imperial Grant | Đã nhận trợ cấp Đế quốc |
| `static_modifiers_l_english.yml` | `STATIC_MODIFIER_NAME_distributed_imperial_circle_grant` | Distributed Imperial Grant | Đã phân phát trợ cấp Đế quốc |

### "Diet" rút gọn cần quyết (5)
| Tệp | Khóa | Nguồn (trích) | Đang dịch |
|---|---|---|---|
| `events/DHE/flavor_bav_l_english.yml` | `flavor_bav.28.historical_info` | …ror Ferdinand II convened the Diet of Regensburg in 1623, where he transferred the elector… | …àng đế Ferdinand II triệu tập Nghị hội Regensburg năm 1623, tại đó ông chuyển phẩm hàm Tuy… |
| `events/DHE/flavor_bav_l_english.yml` | `flavor_bav.29.historical_info` | …re, Ferdinand II convened the Diet of Regensburg in 1623. There, he officially transferred… | … quốc, Ferdinand II triệu tập Nghị hội Regensburg năm 1623. Tại đây, ông chính thức chuyển… |
| `events/hre_events_l_english.yml` | `hre.6.title` | Perpetual Diet Passed | Thông qua Nghị hội Thường trực |
| `events/hre_events_l_english.yml` | `hre.7.title` | The Perpetual Diet of [diet_location.GetNameWithNoTooltip] | Nghị hội Thường trực tại [diet_location.GetNameWithNoTooltip] |
| `hre_circles_l_english.yml` | `bribe_imperial_circle_act` | …target').GetName] to back our Diet proposal. | …etName] để ủng hộ đề xuất tại Nghị viện của ta. |

## 7. Quyết định bổ sung sau kiểm kê (2026-12-29)

Phần 1–6 giữ nguyên như lúc kiểm kê.

- **P6 mở rộng:** Landfriede áp dụng cả `free_cities.13/14/15/17.desc`.
- **Diet rút gọn:** "Nghị viện" khi ngữ cảnh nguồn chỉ rõ Imperial Diet; không áp dụng máy móc cho mọi từ "Diet". `bribe_imperial_circle_act` đúng ngữ cảnh, giữ nguyên.
- **Phân công:** ChatGPT: `hre_events`, `static_modifiers`. Claude: glossary, `hre_circles`, `modifier_types`, `interfaces`.
- **Chưa giao:** `free_cities` (4 khóa), `flavor_bav.28/29.historical_info` (2 khóa).
- **Khóa `hre_events` do ChatGPT:** 11 khóa P1, thêm `hre.6.title`, `hre.7.title` (Diet rút gọn).
- **P5 (Empire):** Pending.
