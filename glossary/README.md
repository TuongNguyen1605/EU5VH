# Quy trình rà soát và phê duyệt thuật ngữ

Tài liệu này quy định cách phát hiện, phân tích, phê duyệt và duy trì thuật ngữ Việt hóa EU5. Đây là hướng dẫn quy trình; `glossary.tsv` vẫn là nguồn dữ liệu chuẩn duy nhất cho thuật ngữ đã được Approved.

## 1. Khi nào phải rà soát?

Thực hiện trước khi dịch mỗi tệp hoặc nhóm tệp mới. Ưu tiên rà các nội dung có mật độ thuật ngữ cao: sự kiện lịch sử, ngoại giao, chiến tranh, chính thể, kinh tế, tôn giáo, luật pháp và thiết chế xã hội. Khi phạm vi chỉ có vài key đơn giản, vẫn phải kiểm tra glossary hiện hành nhưng có thể ghi nhận rằng không phát sinh ứng viên mới.

## 2. Tiêu chí chọn thuật ngữ

Đưa vào danh sách rà soát nếu có ít nhất một đặc điểm:
- Có nhiều nghĩa từ vựng và bản dịch phụ thuộc câu.
- Có nghĩa phổ thông khác với nghĩa cơ chế trong EU5.
- Có sắc thái chính trị, pháp lý, quân sự, tôn giáo hoặc xã hội đặc thù thời kỳ Cận đại.
- Có thể là danh từ, động từ hoặc tính từ với cách dịch khác nhau.
- Thường xuất hiện trong nhiều hệ thống game và dễ bị dịch không nhất quán.
- Bản dịch hiện có trong glossary quá rộng, gây nhập nhằng hoặc có nguy cơ sai trong một ngữ cảnh cụ thể.

Không đưa mọi từ thông dụng vào danh sách chỉ vì chúng có nhiều nghĩa trong từ điển; phải có bằng chứng về ngữ cảnh thực tế trong source.

## 3. Các bước phân tích

Với mỗi thuật ngữ ứng viên:
1. Thu thập các câu/key source đại diện, không tách từ khỏi câu.
2. Xác định từ loại, chủ thể, đối tượng, hành động và hệ thống game liên quan.
3. Gom các lần xuất hiện có cùng nghĩa; tách nhóm khi chức năng hoặc sắc thái khác nhau.
4. Đối chiếu mục hiện hành trong glossary, bao gồm cột `avoid`.
5. Đề xuất bản dịch theo văn phong lịch sử – ngoại giao, đồng thời kiểm tra độ tự nhiên khi đặt cạnh biến và scope trong câu tiếng Việt.

## 4. Mẫu phiếu thuật ngữ

Dùng cấu trúc sau trong tài liệu rà soát hoặc phần thảo luận PR:

| Trường | Nội dung cần ghi |
|---|---|
| English term | Từ/cụm từ nguyên bản |
| Source context | Key và câu source tiêu biểu |
| Meaning in context | Nghĩa và chức năng trong game |
| Proposed Vietnamese | Phương án dịch đề xuất |
| Alternatives | Phương án khác nếu có |
| Distinction rule | Quy tắc phân biệt các nghĩa/ngữ cảnh |
| Risks | Nguy cơ nhập nhằng, sai sắc thái hoặc xung đột glossary |
| Status | Draft / Pending / Approved / Deprecated |
| Decision note | Người/PR phê duyệt, lý do và ngày quyết định |

Một thuật ngữ có thể có nhiều dòng đề xuất nếu có nhiều nghĩa. Phải mô tả điều kiện chọn từng cách dịch, không dùng một bản dịch chung khi điều đó làm mất nghĩa.

## 5. Phê duyệt và cập nhật dữ liệu

- Draft và Pending chỉ là đề xuất, không phải chuẩn dịch.
- Chỉ người phụ trách dự án hoặc người được ủy quyền mới chốt Approved.
- Sau khi Approved, cập nhật `glossary.tsv` theo đúng cấu trúc ba cột hiện hành: `english`, `vietnamese`, `avoid`.
- Không thêm cột, đổi tên cột hoặc thay định dạng TSV nếu chưa kiểm tra và cập nhật toàn bộ công cụ đọc glossary.
- Nếu cấu trúc TSV hiện tại không biểu đạt đủ sắc thái, lưu quy tắc chi tiết trong tài liệu rà soát/ghi chú PR; chỉ đưa bản dịch được chọn và các biến thể cần tránh vào TSV.
- Khi Deprecated, không âm thầm xóa lịch sử quyết định: ghi rõ cách dịch thay thế và phạm vi cần rà lại. Dữ liệu chuẩn trong TSV phải phản ánh phương án hiện hành.

## 6. Kiểm tra sau khi phê duyệt

Trước khi mở PR dịch:
- Tìm toàn bộ lần xuất hiện của thuật ngữ trong phạm vi dịch.
- Kiểm tra từng ngữ cảnh có tuân thủ quy tắc phân biệt đã duyệt hay không.
- Kiểm tra các cách dịch nằm trong cột `avoid`.
- Đảm bảo không biến một quyết định Pending thành cách dịch mặc định.
- Nếu source có nghĩa mới chưa được duyệt, ghi nhận Pending và không tự suy diễn thành quy tắc chung.

Khi một thuật ngữ được thay đổi sau này, xác định các tệp chịu ảnh hưởng và đề xuất cập nhật đồng bộ bằng PR có phạm vi rõ ràng.

## 7. Nguyên tắc cốt lõi

Ưu tiên đúng nghĩa trong ngữ cảnh hơn sự nhất quán máy móc. Nhất quán có nghĩa là cùng một nghĩa được dịch thống nhất; không có nghĩa là mọi nghĩa của một từ tiếng Anh đều phải dùng chung một từ tiếng Việt.


## 8. Quyết định thuật ngữ – England flavor (đã Approved)

Phạm vi: `source/events/DHE/flavor_eng_l_english.yml`. Các phân biệt dưới đây được phê duyệt để áp dụng khi dịch tệp này. Đây là quy tắc theo ngữ cảnh, không phải yêu cầu thay một từ tiếng Anh bằng duy nhất một từ tiếng Việt trong mọi trường hợp.

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Court | **Triều đình** khi chỉ thiết chế/quần thần; **triều chính** khi chỉ hoạt động chính trị trong triều; **tòa án** khi chỉ cơ quan xét xử. |
| Claim | **Quyền kế vị** trong tranh đoạt ngai vàng; **yêu sách** khi đòi hỏi lãnh thổ hoặc quyền lợi. |
| Act | **Đạo luật** khi là văn bản pháp luật; **hành động/việc làm** khi là hành vi. |
| Order | **Trật tự** trong nghĩa trật tự xã hội/chính trị; **mệnh lệnh** khi là chỉ thị; **dòng tu** với tổ chức tu trì; **hiệp sĩ đoàn/huân đoàn** với thiết chế hiệp sĩ như Order of the Garter; **hội/hiệp hội/đoàn** khi ngữ cảnh thực sự chỉ một tổ chức có quy chế. Không dịch máy móc mọi trường hợp thành “Hội”. |
| Union | **Liên hiệp** khi chỉ một thực thể hoặc mối liên kết chính trị; **hợp nhất** khi nhấn mạnh quá trình thống nhất các thực thể/chủ thể chính trị. |
| Crown | **Vương thất** khi chỉ nhà vua và thiết chế/quyền lợi của hoàng gia; **Vương quyền** chỉ dùng khi source nói đến quyền lực cai trị, không thay thế máy móc cho Crown. |
| Parliament | **Nghị viện** cho cơ quan; giữ cách diễn đạt tự nhiên theo ngữ cảnh khi Parliament làm chủ thể của một phiên họp, quyết nghị hoặc hành động lập pháp. |
| Bill | **Dự luật** trong ngữ cảnh lập pháp; **hóa đơn/khoản phải thanh toán** trong ngữ cảnh tiền bạc. |
| Commission | **Ủy ban** khi chỉ cơ quan/nhóm được lập ra; **ủy nhiệm/sự ủy thác** khi chỉ hành vi hoặc thẩm quyền được giao. Tên thiết chế riêng phải dịch theo chức năng và lịch sử của thiết chế. |
| Office | **Chức vụ** khi chỉ vị trí công quyền; **công sở/văn phòng** khi chỉ nơi làm việc hoặc cơ quan. |
| State | **Nhà nước** khi nhấn mạnh thiết chế, bộ máy và quyền lực công; **quốc gia** khi nhấn mạnh thực thể chính trị hoặc cộng đồng lãnh thổ. **Trạng thái/tình trạng** khi chỉ tình thế hoặc điều kiện. |
| Subject | **Nước phụ thuộc** khi là thuật ngữ quan hệ giữa các quốc gia theo glossary; **thần dân** khi chỉ người thuộc quyền quân chủ; **đối tượng chịu quyền tài phán** trong văn cảnh pháp lý. |
| Power | **Quyền lực/quyền hạn** khi nói về thẩm quyền; **sức mạnh/năng lực** khi nói về khả năng; **cường quốc** khi chỉ một quốc gia có thế lực. |
| Right | **Quyền** khi chỉ quyền hợp pháp/lợi ích; **lẽ phải** khi nói về tính chính đáng; các nghĩa chỉ phương hướng phải dịch theo văn cảnh. |
| Interest | **Lợi ích/quyền lợi** trong chính trị và ngoại giao; **tiền lãi** trong tài chính; **sự quan tâm** trong nghĩa thông thường. |
| Settlement | **Thỏa thuận/dàn xếp** trong đàm phán; **khoản dàn xếp/bồi hoàn** trong ngữ cảnh tiền bạc; **khu định cư** khi chỉ nơi cư trú được lập mới. |
| Movement | **Phong trào** khi chỉ vận động chính trị/tôn giáo/xã hội; **sự di chuyển** hoặc **động thái** theo nghĩa hành động/chuyển dịch. |
| Establishment | **Sự thành lập/thiết lập** khi chỉ hành động hoặc quá trình; **giới cầm quyền/thiết chế hiện hữu** khi chỉ cơ cấu quyền lực; riêng thuật ngữ cơ chế game **Establishment** tiếp tục là **Mức vững vàng** theo glossary. |
| Common | **Đất công/đất chung** trong ngữ cảnh quyền sử dụng đất; **thường dân** khi chỉ dân chúng; **chung/thông thường** trong nghĩa phổ thông. |
| Land | **Đất đai/đất nông nghiệp** khi nói về đất; **lãnh thổ** khi nói về phạm vi cai trị; **điền sản** khi chỉ bất động sản/đất thuộc quyền sở hữu. |
| Head | **Người đứng đầu** cho chức trách; **người đứng đầu Giáo hội** trong ngữ cảnh giáo quyền; dịch là **đầu** trong ngữ cảnh xử trảm hoặc bộ phận cơ thể. |
| Title | **Tiêu đề** cho nhãn/đầu đề giao diện và sự kiện; **tước hiệu** cho địa vị quý tộc/quân chủ; **danh hiệu** cho tên gọi hoặc vinh dự. |
| Levy | Danh từ chỉ lực lượng quân sự theo cơ chế game: **Quân trưng tập**; động từ chỉ việc huy động/áp thu phải dịch theo đối tượng, như **trưng tập** quân hoặc **đánh/thu** thuế. |
| Regular | **Quân chính quy** khi chỉ loại quân theo glossary; **thường lệ/thường trực/chính thức** khi bổ nghĩa cho hoạt động, chức vụ hoặc quy trình, tùy câu. |
| House | **Viện** trong House of Commons/House of Lords; **dòng tộc** khi chỉ gia tộc; **nhà** khi chỉ nơi cư trú hoặc công trình. |
| Lord | **Lãnh chúa/quý tộc** theo địa vị và chức năng; giữ cách dịch tước hiệu/chức danh riêng theo thiết chế cụ thể, không đồng nhất mọi trường hợp. |
| Property | **Tài sản/điền sản/bất động sản** trong ngữ cảnh sở hữu; **thuộc tính** trong ngữ cảnh đặc điểm của sự vật. |
| Trade | **Thương mại** theo glossary khi chỉ hoạt động trao đổi, buôn bán; không dùng “giao dịch” làm cách dịch mặc định. |
| Company | **Công ty thương mại/hội buôn** cho các tổ chức thương mại được đặc quyền trong thời kỳ; không mặc định mang nghĩa công ty hiện đại. |
| Colony | **Thuộc địa** khi chỉ lãnh thổ dưới quyền cai trị; **khu định cư** khi nhấn mạnh nơi người dân đến định cư, tùy ngữ cảnh lịch sử. |
| Church | **Giáo hội** khi chỉ tổ chức/tập thể tôn giáo; **nhà thờ** khi chỉ công trình hoặc địa điểm thờ phụng. |
| Faith | **Đức tin/tín ngưỡng** theo sắc thái; các tước hiệu tôn giáo như Defender of the Faith phải diễn đạt tự nhiên theo văn phong lịch sử. |
| Reform | **Cải cách** cho thay đổi thể chế/xã hội; **phong trào cải cách** khi chỉ một trào lưu; **sửa đổi** cho hành vi điều chỉnh cụ thể. |
| Patronage | **Sự bảo trợ/đỡ đầu**; **bảo trợ vương thất/hoàng gia** khi chủ thể bảo trợ là quân chủ. |
| Port | **Cảng/hải cảng** cho địa điểm hoặc cơ sở hàng hải; **thành phố cảng** khi nhấn mạnh đô thị. |

Các mục đã có trong `glossary.tsv` tiếp tục giữ giá trị chuẩn hiện hành; bảng này bổ sung phạm vi nghĩa và quy tắc chọn cách dịch, không âm thầm thay thế các mục Approved trước đó. Với các từ đa nghĩa chưa có một giá trị đơn nhất thích hợp cho cột `vietnamese`, quy tắc ngữ cảnh tại đây là căn cứ áp dụng trong phạm vi đã nêu. Nếu phát hiện nghĩa mới ngoài các nhóm trên, phải ghi Pending và xin duyệt trước khi dùng như quy tắc chung.


## 9. Quyết định thuật ngữ – Hamburg flavor (đã Approved)

Phạm vi: `source/events/DHE/flavor_ham_l_english.yml`. Các cách dịch sau được duyệt theo ngữ cảnh lịch sử ngân hàng và thương mại Hamburg:

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Bank | **Ngân hàng** khi chỉ thiết chế tài chính. |
| Merchant bank | **Ngân hàng thương nhân**; không đồng nhất với loại hình ngân hàng thương mại hiện đại. |
| Banking house | **Nhà ngân hàng tư nhân**; chỉ cơ sở kinh doanh ngân hàng tư nhân, thường do một gia tộc điều hành. |
| Public exchange bank | **Ngân hàng hối đoái công**; thiết chế công nhận tiền ký gửi và phục vụ thanh toán, hối đoái. |
| Exchange (currency) | **Hối đoái** khi nói về chuyển đổi tiền tệ; dùng **trao đổi** trong nghĩa hàng hóa hoặc giao dịch thông thường. |
| Credit | **Tín dụng** trong ngữ cảnh cấp vốn và tín dụng thương mại. |
| Financier | **Nhà tài chính**; người hoạt động chuyên môn trong lĩnh vực vốn và tài chính. |
| Patron (financial trustee) | **Người ủy thác** khi là người giao phó tài chính cho chủ thể khác quản lý; không dùng nghĩa **người bảo trợ** trong ngữ cảnh này. |
| Steward (manage/protect) | **Trông coi/vun đắp** khi chỉ trách nhiệm quản lý, gìn giữ hoặc phát triển sự thịnh vượng được giao phó. |


## 10. Quyết định thuật ngữ – Genoa–Tunis flavor (đã Approved)

Phạm vi: `source/events/DHE/flavor_gen_tun_l_english.yml`. Các cách dịch dưới đây được duyệt theo ngữ cảnh chinh phục, cướp phá và chuyển nhượng lãnh thổ tại Tripoli:

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Ripe for the Taking | **Sẵn cơ hội để chiếm lấy**; diễn tả một mục tiêu yếu thế, thuận lợi cho việc chiếm đoạt. |
| Plunder | **Cướp phá** khi chỉ hành động cướp bóc vùng đất hoặc duyên hải sau khi đổ bộ/chinh phục. |
| Auction off | **Đem bán đấu giá** khi chuyển nhượng chiến lợi phẩm hoặc lãnh thổ cho bên trả giá. |
| Tribe | **Bộ tộc** khi chỉ cộng đồng chính trị – xã hội lân cận trong bối cảnh lịch sử này. |
| Transfer ownership | **Chuyển giao quyền sở hữu** khi nói về việc trao quyền sở hữu lãnh thổ cho một chủ thể khác. |
| Sale (territorial transaction) | **Việc chuyển nhượng** khi chỉ giao dịch bán lãnh thổ; phân biệt với **Settlement – Thỏa thuận** trong ngữ cảnh dàn xếp/đàm phán. |
| Acquisition (territorial) | **Sự thâu nhận** khi nói về việc thu nhận lãnh thổ vào quyền kiểm soát; không mặc định là mua lại bằng tiền. |
| Audacity | **Sự ngang nhiên** khi nhấn mạnh hành vi táo tợn, trơ tráo của đối phương. |



## 11. Quyết định thuật ngữ – Livonia flavor (đã Approved)

Phạm vi: `source/events/DHE/flavor_liv_l_english.yml`. Các cách dịch dưới đây được duyệt theo ngữ cảnh Liên minh Livonia và các sự kiện văn hóa – tôn giáo:

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Confederation | **Liên minh liên bang** khi chỉ thiết chế liên kết các thực thể chính trị có quyền tự trị; không giản lược thành liên minh quân sự thông thường. |
| Subject(s) | **Nước phụ thuộc** theo glossary khi chỉ các thực thể chính trị lệ thuộc. |
| Vassal | **Chư hầu** theo glossary khi chỉ thế lực hoặc chủ thể lệ thuộc. |
| Landed bishop | **Giám mục lãnh địa** khi chỉ giám mục nắm giữ lãnh địa và quyền lợi gắn với lãnh địa ấy. |
| Subservient | **Phụ thuộc** khi mô tả vị thế lệ thuộc của một đẳng cấp hoặc thiết chế. |
| Vested power | **Thẩm quyền được trao** khi chỉ quyền lực được trao và bảo đảm trong một thiết chế chính trị. |
| Cleric | **Giáo sĩ** khi chỉ người thuộc hàng giáo sĩ. |
| Commission (a work of art) | **Đặt làm** khi chỉ việc thuê/đặt một tác phẩm được sáng tác. |
| Chronicle | **Biên niên sử** khi chỉ tác phẩm ghi chép lịch sử theo trình tự thời gian. |
| Banish | **Lưu đày** khi chỉ hình phạt buộc một người rời khỏi lãnh thổ. |

## 12. Quyết định thuật ngữ – Building events (đã Approved)

Phạm vi: `source/events/economy/building_events_l_english.yml`. Các cách dịch dưới đây được duyệt theo ngữ cảnh xung đột giữa đại học và cộng đồng đô thị:

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| University | **Đại học** khi chỉ thiết chế giáo dục bậc cao. |
| Learning institution | **Thiết chế học thuật** khi nhấn mạnh tổ chức/thiết chế đào tạo và học thuật, không chỉ một tòa nhà trường học. |
| Alumni | **Cựu sinh viên** khi chỉ những người từng theo học tại một đại học. |
| Clamp down on | **Dẹp bỏ** khi chỉ hành động của chính quyền nhằm chấm dứt một phong trào hoặc hoạt động bị xem là chống đối. |
| Education rebellion | **Cuộc phản kháng trong giáo dục** trong ngữ cảnh phong trào chống đối nảy sinh từ giới học thuật; không hàm ý khởi nghĩa chính trị. |
| Refugees | **Người lánh nạn** khi chỉ học giả/sinh viên buộc phải rời khỏi đại học cũ; không mặc định là người tị nạn do chiến tranh. |
| Town and Gown | **Giới học đường và cư dân thị trấn** khi chỉ quan hệ giữa cộng đồng đại học và cư dân địa phương. |
| Townsfolk | **Cư dân thị trấn** khi chỉ cộng đồng dân cư đô thị địa phương. |
| Rights (university privileges) | **Quyền lợi** trong câu mô tả những quyền khác biệt mà sinh viên được hưởng nhờ sự bảo hộ của giới giáo sĩ. |
| Riots | **Bạo loạn** khi chỉ tình trạng bạo lực tập thể trong đô thị. |


## 13. Quyết định thuật ngữ – Banking events (đã Approved)

Phạm vi: `source/events/economy/banking_l_english.yml`. Các cách dịch dưới đây được duyệt theo ngữ cảnh lịch sử ngân hàng và thương mại của các gia tộc Augsburg:

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Mercantile patriciate | **Tầng lớp quý tộc thương nhân** khi chỉ tầng lớp gia đình thương nhân giàu có nắm địa vị chính trị tại đô thị. |
| Banking family | **Gia tộc ngân hàng** khi chỉ dòng họ duy trì hoạt động ngân hàng qua nhiều thế hệ. |
| House of Habsburg | **Nhà Habsburg** khi chỉ dòng tộc và triều đại. |
| Monopoly | **Thế độc quyền** khi chỉ vị thế kiểm soát gần như toàn bộ một thị trường. |
| Boon | **Mối lợi** khi chỉ lợi ích kinh tế mà một hoạt động đem lại cho địa phương. |
| Open for business | **Bắt đầu hoạt động kinh doanh** khi chỉ việc một gia tộc/cơ sở chính thức bước vào hoạt động tại địa điểm mới. |
| Banking services | **Dịch vụ ngân hàng** khi chỉ các hoạt động tài chính do gia tộc/cơ sở ngân hàng cung cấp. |
| Trading posts | **Thương điếm** khi chỉ cơ sở thương mại đặt tại các thành phố hoặc vùng đất khác. |
| Age of Discovery | **Thời đại Khám phá** khi chỉ giai đoạn lịch sử hàng hải và thám hiểm. |
| Put Augsburg on the map | **Đưa Augsburg lên bản đồ thương mại**; diễn đạt việc khiến thành phố trở nên nổi bật và có danh tiếng trong mạng lưới thương mại. |

## 14. Quyết định thuật ngữ – Border Friction (đã Approved)

Phạm vi: `source/events/diplomacy/border_friction_l_english.yml`. Các cách dịch dưới đây được duyệt theo ngữ cảnh bất hòa ngoại giao phát sinh từ yêu sách lãnh thổ giữa các đồng minh:

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Border Friction | **Căng thẳng biên giới** khi chỉ tình trạng bất hòa chính trị – ngoại giao do tranh chấp yêu sách lãnh thổ; không dùng **xung đột biên giới**, vì chưa nhất thiết xảy ra giao tranh. |
| Faction | **Phe phái** khi chỉ một nhóm có ảnh hưởng trong một đẳng cấp hoặc thiết chế chính trị. |
| Outrage | **Sự phẫn nộ** khi chỉ phản ứng công chúng mạnh mẽ trước một tình trạng bị xem là bất công. |
| Positive spin | **Trình bày theo hướng có lợi** khi chỉ cách chính quyền diễn giải tình hình nhằm cải thiện dư luận; không mặc định hàm ý bóp méo sự thật. |
| Broadsheet | **Tờ báo khổ rộng** khi chỉ ấn phẩm in được phổ biến rộng rãi và công khai bày tỏ quan điểm chính trị; không đồng nhất với truyền đơn. |
| Invectives | **Lời lẽ công kích** khi chỉ những lời lẽ gay gắt nhằm công kích chính quyền hoặc đối phương. |
| Renounce (territorial claim) | **Từ bỏ yêu sách** khi chủ thể chủ động tuyên bố không còn theo đuổi yêu sách lãnh thổ. |
| Revoke (territorial claim) | **Rút lại yêu sách** khi chính quyền chính thức hủy bỏ yêu sách đã nêu hoặc duy trì trước đó. |


## 15. Quyết định thuật ngữ – Kanem–Bornu flavor (đã Approved)

Phạm vi: `source/events/DHE/flavor_kbo_l_english.yml`. Các cách dịch dưới đây được duyệt theo ngữ cảnh lịch sử Kanem–Bornu, Hồi giáo và sự hình thành quyền lực quanh hồ Chad:

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Founding | **Thành lập** khi chỉ việc lập nên một đô thị hoặc kinh đô. |
| Fortified city | **Thành trì** khi chỉ đô thị được xây dựng và củng cố để phòng thủ. |
| Orthodoxy (Islamic doctrine) | **Tính chính thống** khi nói về sự phù hợp với giáo lý Hồi giáo; không dùng **Chính thống giáo**, vốn dễ bị hiểu là một nhánh Kitô giáo. |
| Syncretism (religion) | **Dung hợp tôn giáo** khi chỉ sự kết hợp các yếu tố từ nhiều tín ngưỡng. |
| Purge (religious) | **Thanh trừng** khi chỉ việc loại bỏ những biểu hiện hoặc thành phần bị xem là đi ngược đường lối tôn giáo. |
| Hajj | **Hajj (cuộc hành hương đến Mecca)**; giữ tên nghi lễ Hồi giáo, có thể giải nghĩa ở lần xuất hiện cần thiết. |
| Legalism (Islamic legal principles) | **Pháp trị** trong tệp này, chỉ khuynh hướng đề cao các nguyên tắc pháp lý trong đời sống Hồi giáo; không đồng nhất với học thuyết Pháp gia Trung Hoa. |
| Succession war | **Chiến tranh kế vị** khi tranh chấp quyền kế vị chuyển thành chiến tranh. |
| Reconquest | **Tái chinh phục** khi giành lại vùng đất từng bị mất. |
| Relocation (population) | **Di dời** khi nói về việc buộc một cộng đồng dân cư chuyển nơi sinh sống; phân biệt với **Relocation – Dời đô** trong ngữ cảnh chuyển kinh đô. |


## 16. Quyết định thuật ngữ – Union, State và Nation (đã Approved)

Phạm vi: áp dụng thống nhất trong toàn bộ dự án, theo nghĩa chính trị – lịch sử của từng câu source. Không thay thế máy móc một từ tiếng Anh bằng một bản dịch duy nhất khi ngữ cảnh thay đổi.

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Union | **Liên hiệp** khi chỉ một thực thể chính trị hoặc mối liên kết giữa các thực thể chính trị; **hợp nhất** khi nhấn mạnh quá trình thống nhất. |
| State | **Nhà nước** khi nhấn mạnh thiết chế, bộ máy và quyền lực công; **quốc gia** khi nhấn mạnh thực thể chính trị hoặc cộng đồng lãnh thổ. |
| Nation | **Dân tộc** khi nhấn mạnh cộng đồng có chung bản sắc, lịch sử hoặc văn hóa; **quốc gia** khi nhấn mạnh thực thể chính trị có lãnh thổ và chủ quyền. |

Khi phân định, căn cứ vào chức năng của từ trong câu: thiết chế cai trị là **Nhà nước**; cộng đồng lịch sử – văn hóa là **dân tộc**; thực thể chính trị – lãnh thổ là **quốc gia**. Với **Union**, phân biệt tên gọi/cấu trúc liên kết (**Liên hiệp**) với hành động hoặc tiến trình thống nhất (**hợp nhất**).

## 17. Quyết định thuật ngữ – Government names (đã Approved)

Phạm vi: `source/government_names_l_english.yml` (PR #114, #117). Các hạng chính thể và tước hiệu đã được ghi vào `glossary.tsv`. Bảng dưới đây bổ sung **quy tắc ngữ cảnh** cho các từ đa nghĩa mà một giá trị TSV đơn chưa biểu đạt đủ; áp dụng theo ngữ cảnh, không thay thế máy móc.

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| United (tiền tố) | **Hợp chúng** trong *United States* → "Hợp chúng quốc"; **Liên hiệp** trong *United Kingdom*, *United Provinces* → "Liên hiệp". |
| Commonwealth | **Cộng hòa Thịnh vượng chung** với British Commonwealth; **Liên bang Thịnh vượng chung** với Bohemia và Ba Lan–Litva. |
| Prince / Princess | **Thân vương / Nữ Thân vương** (German/HRE); **Vương công / Nữ Vương công** (Russian/Slavic); **Hoàng tử / Công chúa** (phổ thông, tước hiệu ngắn). |
| Queen | **Nữ vương** khi là nữ quân chủ trị vì (queen regnant); **Vương hậu** khi là phối ngẫu quân chủ (queen consort / *Queen-Consort*). |
| Crown | **Vương thất** khi chỉ nhà vua và thiết chế hoàng gia (hạng `rank_kingdom_crown` = "Vương thất"); **Vương quyền** chỉ dùng khi nói quyền lực cai trị (xem §8). |
| Order (quân) | **Dòng Hiệp sĩ** với thiết chế hiệp sĩ (Teutonic Order…); phân biệt với *Order* = trật tự/mệnh lệnh/dòng tu đã quy tắc ở §8. |
| Theocracy | **Thần quyền quốc** khi chỉ hạng/chế độ; **thần quyền** khi làm tính từ hoặc chỉ nguyên tắc (divine sovereignty). |
| Successor / Heir | **Người kế nhiệm** cho *Successor*; **Người kế vị** cho *Heir* (đã Approved). Không dùng "Người kế vị" cho *Successor*. |
| Chieftain / Chief (hạng bộ tộc trong `government_names`) | **Phân biệt ngữ cảnh:** *Chieftain* nghĩa tù trưởng bộ tộc chung = **Tù trưởng** (đã Approved trong `glossary.tsv`). Riêng hạng/tước hiệu bộ tộc trong `government_names` (Chieftain/Chief/Chieftess/Chieftainess) dịch là **Thủ lĩnh / Nữ Thủ lĩnh** (quyết định B4). Mục *Chieftain → Tù trưởng* không đặt `avoid` nên hai cách dùng không mâu thuẫn; không coi "Thủ lĩnh" trong `government_names` là cách dịch sai. |
| League | **Liên minh** (khớp "Liên minh Hanse"); tránh "Liên đoàn" khi chỉ thiết chế league. |
| Caliphate | **Đế quốc Khalip**; tránh "Vương triều Khalip" (xung đột với *Dynasty = Dòng tộc*). |
| Colony | **Thuộc địa** khi chỉ lãnh thổ cai trị; **khu định cư** khi nhấn mạnh nơi định cư (xem §8) — nên không đưa "khu định cư" vào cột `avoid` của *Colony*. |

Ghi chú bổ sung: giữ endonym (không ghi glossary) cho Landgrave/Landgraviate, Hetman/Hetmanate, Despot/Despotate, Signoria/Signore/Signora, Potestaat, Fogde, Ältermann, Tanist, Ballei, Hochmeister/Landkomtur/Landmeister, Schultheiß, Canton, 'Amīr, Bey/Begum, Hajib, Sultan/Sultana và các tước hiệu bản địa khác, cùng toàn bộ tên nghị viện riêng (Sanhedrin, Reichstag, Sejm, Cortes…). Archduchy trùng "Đại Công quốc" với Grand Duchy, Archduke trùng "Đại Công tước" với Grand Duke, Magistrate trùng "Thẩm phán" với Judge — chấp nhận trùng theo quyết định rà soát B11.


## 18. Quyết định thuật ngữ – England flavor: bổ sung (đã Approved)

Phạm vi: `source/events/DHE/flavor_eng_l_english.yml`. Các cách dịch và phân biệt dưới đây được phê duyệt để áp dụng trong toàn bộ tệp:

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Heresy / Heretic | **Dị giáo / kẻ dị giáo** khi chỉ giáo lý hoặc người bị xem là đi ngược giáo lý chính thống của Giáo hội. |
| Enclosure | **Phong trào rào đất** khi chỉ phong trào lịch sử; **rào đất** khi chỉ hành động rào kín đất công hoặc đất canh tác. |
| Landowner | **Địa chủ** khi chỉ tầng lớp hoặc cá nhân sở hữu đất đai trong quan hệ kinh tế – xã hội nông thôn; tránh dùng **chủ đất** làm cách dịch mặc định. |
| Tenant farmer | **Tá điền** khi chỉ người canh tác đất thuộc quyền sở hữu của người khác. |
| Poll tax | **Thuế thân** khi chỉ sắc thuế đánh trực tiếp trên đầu người. |
| Ordinance | **Sắc lệnh** khi chỉ văn bản quy phạm do nhà vua hoặc chính quyền ban hành; trong *Ordinance of Laborers* dùng **Sắc lệnh về Người lao động**. |
| Laborer | **Người lao động** khi chỉ tầng lớp lao động trong bối cảnh luật lệ tiền công và thiếu hụt nhân lực. |
| Serfdom | **Chế độ nông nô** khi chỉ chế độ lệ thuộc thân phận và nghĩa vụ của nông dân trong trật tự phong kiến; phân biệt với **Nông nô** là giá trị xã hội trong glossary. |
| Justice of the Peace | **Thẩm phán hòa giải** khi chỉ chức vụ tư pháp địa phương có nhiệm vụ duy trì trật tự và giải quyết khiếu kiện nhỏ. |
| Admiralty | **Bộ Hải quân** khi chỉ thiết chế chỉ huy và quản lý hải quân; *Board of Admiralty* dịch là **Hội đồng Hải quân**. |
| Privateer | **Tàu tư lược** khi chỉ con tàu theo thuật ngữ hiện có; **tư nhân vũ trang được cấp phép** khi chỉ cá nhân được nhà nước cấp phép đánh phá tàu thuyền đối phương. |
| Charter | **Hiến chương** khi chỉ văn kiện ban cấp quyền và quy định địa vị pháp lý; động từ *to charter* trong ngữ cảnh thuê tàu/phương tiện dịch theo hành động **thuê**. |
| Prerogative | **Đặc quyền quân chủ** khi chỉ quyền riêng thuộc quân chủ, đặc biệt là quyền được thực thi theo vương quyền. |

| Manorial system | **Chế độ trang viên** khi chỉ hệ thống kinh tế – xã hội nông thôn xoay quanh trang viên; không đồng nhất hoàn toàn với chế độ phong kiến nói chung. |
| Indentured servant | **Người lao động khế ước** khi chỉ người phải lao động trong một thời hạn theo khế ước để hoàn thành nghĩa vụ; phân biệt với nô lệ. |
| Cinque Ports | **Ngũ Cảng** là tên gọi lịch sử của liên minh các cảng ở miền Đông Nam nước Anh. |
| Lord Warden | **Quan trấn thủ Ngũ Cảng** là chức vụ lịch sử gắn với việc đứng đầu và đại diện cho Ngũ Cảng; không mặc định dịch là thống đốc. |
| Portsmen | **Cư dân Ngũ Cảng** khi chỉ cộng đồng gắn với các cảng thuộc liên minh này. |
| Allegiance | **Lòng trung thành** khi chỉ sự trung thành về chính trị đối với quân chủ hoặc quốc gia; phân biệt với quan hệ phiên thuộc. |
| The Towering Apartments | **Dinh thự uy nghi** trong tên sự kiện này, chỉ nơi ở quy mô lớn của quân chủ tại khu vực Tháp London; không dịch máy móc là căn hộ cao tầng. |


## 19. Quyết định thuật ngữ – England flavor: tu viện phụ thuộc ngoại quốc (đã Approved)

Phạm vi: `source/events/DHE/flavor_eng_l_english.yml`, sự kiện 14. Các thuật ngữ dưới đây phản ánh cơ cấu tu trì tại Anh thời Trung đại và Cận đại, đặc biệt là những cơ sở có quan hệ lệ thuộc với nhà dòng ở nước ngoài.

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Alien Priory / Alien Priories | **Tu viện phụ thuộc ngoại quốc**: tu viện nằm trên lãnh thổ Anh nhưng chịu quyền kiểm soát hoặc lệ thuộc vào một nhà dòng ở nước ngoài; không dịch đơn giản thành “tu viện ngoại quốc”. |
| Priory | **Tu viện** khi chỉ cơ sở tu trì. |
| Prior | **Tu viện trưởng** khi chỉ người đứng đầu một priory. |
| Religious house | **Nhà dòng** khi chỉ thiết chế hoặc cộng đồng tu trì; phân biệt với công trình tu viện. |
| Revenue / Revenues | **Nguồn thu** khi chỉ khoản thu tài chính từ cơ sở tu trì hoặc tài sản. |



## 20. Quyết định thuật ngữ – England flavor (sự kiện 21–27, đã Approved)

Phạm vi: `source/events/DHE/flavor_eng_l_english.yml`. Các thuật ngữ được duyệt cho nội dung về thị trường chứng khoán, độc quyền thương mại, quyền của Nghị viện, hàng hải và chính sách tôn giáo.

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Speculator | **Nhà đầu cơ** khi chỉ người tham gia đầu cơ hàng hóa hoặc tài sản. |
| Stockbroker | **Nhà môi giới chứng khoán** khi chỉ người môi giới giao dịch chứng khoán. |
| Stock Exchange | **Sở giao dịch chứng khoán** khi chỉ thiết chế/thị trường có tổ chức để giao dịch chứng khoán. |
| Bawdy Trading | **Giao dịch hỗn tạp**: tên modifier chỉ hoạt động giao dịch ồn ào, lộn xộn, thiếu quy củ tại các cơ sở công cộng. |
| Petition of Right(s) | **Thỉnh nguyện thư về quyền**: văn kiện đệ trình lên quân chủ nhằm xác lập và bảo vệ các quyền, giới hạn quyền lực hoàng gia. |
| Navigation Act | **Đạo luật Hàng hải**: đạo luật điều tiết vận tải và thương mại đường biển, đặc biệt là quy định tàu thuyền được phép chuyên chở hàng hóa. |
| Declaration of Indulgence | **Tuyên bố Khoan dung**: tuyên bố của quân chủ nhằm nới lỏng các hạn chế tôn giáo. |
| Test Act | **Đạo luật Thử thách**: đạo luật buộc người giữ chức vụ công phải đáp ứng điều kiện tuyên thệ/tín ngưỡng; trong bối cảnh Anh thế kỷ XVII, dùng để loại người Công giáo và những người không theo Anh giáo khỏi chức vụ công. |


## 21. Quyết định thuật ngữ – England flavor (sự kiện 28–34, đã Approved)

Phạm vi: `source/events/DHE/flavor_eng_l_english.yml`. Các thuật ngữ dưới đây thuộc chủ đề tài chính công, phong trào Jacobite, chính trị Anh thế kỷ XVIII, sự kiện Jenkins và thương mại Đông Ấn.

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| National Bank | **Ngân hàng quốc gia** khi chỉ thiết chế ngân hàng được thành lập để phục vụ tài chính của quốc gia. |
| Government Stocks | **Công trái chính phủ** khi chỉ chứng khoán nợ do chính phủ phát hành để huy động vốn. |
| Bond | **Trái phiếu** khi chỉ công cụ nợ, đặc biệt là công cụ nợ dài hạn có thể được bán cho nhà đầu tư. |
| Jacobite | **Phe Jacobite** khi chỉ phong trào hoặc lực lượng chính trị ủng hộ dòng Stuart; **người Jacobite** khi chỉ cá nhân tham gia phong trào. |
| Statecraft | **Nghệ thuật trị quốc** khi chỉ năng lực và phương thức điều hành quốc gia, kết hợp ngoại giao và quyền lực chính trị. |
| Jenkins' Ear | **Tai của thuyền trưởng Jenkins** trong tên sự kiện lịch sử năm 1731, gắn với vụ việc được viện dẫn làm cớ cho Chiến tranh Jenkins' Ear. |
| East India Company | **Công ty Đông Ấn** khi chỉ công ty thương mại Anh hoạt động tại châu Á. |
| First Lord of the Treasury | **Đệ nhất Đại thần Ngân khố** khi chỉ chức vụ đứng đầu Ngân khố Anh. |
| Chancellor of the Exchequer | **Đại thần Ngân khố** khi chỉ chức vụ phụ trách tài chính công và ngân sách quốc gia; phân biệt với Đệ nhất Đại thần Ngân khố. |


## 22. England flavor – sự kiện 35–42

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Methuen Agreement | **Thỏa thuận Methuen** trong tên sự kiện; khi mô tả văn kiện lịch sử năm 1703 có thể dùng **Hiệp ước Methuen**. |
| Gunpowder Plot | **Âm mưu Thuốc súng**, âm mưu năm 1605 nhằm ám sát James I và phá hủy Nghị viện. |
| Social Contract | **Khế ước xã hội**, thuật ngữ triết học chính trị gắn với Hobbes và Locke. |
| Free Market | **Thị trường tự do**, chỉ cơ chế trao đổi ít bị can thiệp bởi nhà nước. |
| Natural Rights | **Quyền tự nhiên**, những quyền vốn có của con người, không phải quyền do nhà nước ban cấp. |
| Political Economy | **Kinh tế chính trị**, lĩnh vực nghiên cứu quan hệ giữa kinh tế và tổ chức chính trị. |
| Laissez-faire Capitalism | **Chủ nghĩa tư bản tự do kinh doanh**, có thể giữ nguyên *laissez-faire* khi cần nhấn mạnh thuật ngữ học thuật. |
| Invisible Hand | **Bàn tay vô hình**, khái niệm kinh tế học gắn với Adam Smith. |


## 23. England flavor – sự kiện 43–49

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Playwright | **Nhà viết kịch** khi chỉ người sáng tác kịch sân khấu. |
| Dramatist | **Nhà soạn kịch** khi chỉ người sáng tác tác phẩm kịch; trong văn cảnh giới thiệu Shakespeare, phân biệt với *playwright* để phản ánh sắc thái rộng hơn của cách gọi nghề nghiệp/văn chương. |
| Actor | **Diễn viên** khi chỉ người biểu diễn trên sân khấu. |
| Sympathizer | **Người ủng hộ** khi chỉ người có cảm tình và hậu thuẫn một phong trào hoặc tư tưởng. |
| Crack down on | **Trấn áp** khi chỉ hành động của chính quyền nhằm mạnh tay ngăn chặn một nhóm hoặc hoạt động bị xem là đe dọa trật tự. |
| Cadet branch | **Chi thứ** khi chỉ nhánh thứ cấp của một dòng tộc, phát sinh từ một nhánh hoặc tổ tiên chung nhưng không thuộc dòng chính kế thừa. |
| Legitimist | **Người theo chính thống** khi chỉ người ủng hộ quyền kế vị được xem là hợp pháp theo nguyên tắc huyết thống/chính thống của một vương triều. |



## 24. Quyết định thuật ngữ – England flavor, events 50–57 (đã Approved)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Forme of Cury | Giữ nguyên tên riêng của tuyển tập công thức nấu ăn thời Richard II: **Forme of Cury**. |
| Order of the Garter | **Hiệp sĩ đoàn Garter**; đây là thiết chế hiệp sĩ, không phải một huân chương thông thường. |
| Brotherhood of knights | **Huynh đệ đoàn hiệp sĩ** khi chỉ cộng đồng hiệp sĩ được tổ chức thành đoàn. |
| Retinue | **Đoàn tùy tùng** khi chỉ nhóm người thân cận phục vụ quân chủ hoặc một nhân vật quyền quý. |
| Fieschi Letter | **Thư Fieschi**; giữ tên riêng của văn kiện lịch sử. |
| Ordinance of Laborers | **Sắc lệnh về người lao động**; văn bản pháp luật năm 1349. |
| Wage and price control | **Ấn định tiền công và kiểm soát giá cả** trong ngữ cảnh biện pháp quản lý kinh tế bằng sắc lệnh. |
| Peasants' Revolt | **Khởi nghĩa Nông dân** khi chỉ cuộc khởi nghĩa lịch sử tại Anh năm 1381. |
| Sacking | **Cướp phá** khi chỉ hành động chiếm đoạt và phá hoại sau khi đột nhập một địa điểm. |
| Paraphernalia (government) | **Vật dụng và trang bị công quyền** khi chỉ đồ dùng, trang bị và biểu trưng thuộc chính quyền. |
| Valet de chambre | **Thị thần** trong ngữ cảnh chức vụ phục dịch thân cận tại triều đình. |
| Barrister | **Luật sư tranh tụng**; phân biệt với cách gọi chung cho mọi người hành nghề luật. |


## 25. Quyết định thuật ngữ – England flavor, events 58–65 (đã Approved)

Phạm vi: `source/events/DHE/flavor_eng_l_english.yml`. Các thuật ngữ thuộc văn học Trung đại, Kitô giáo, kiến trúc và quy chế pháp lý của thợ mỏ thiếc tại Cornwall và Devon.

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Anchoress | **Nữ ẩn tu** khi chỉ nữ tu sống biệt lập, chuyên tâm cầu nguyện trong một không gian tu hành khép kín. |
| Passion of Christ | **Cuộc Thương khó của Chúa Kitô** khi chỉ những đau khổ và sự chịu nạn của Chúa Kitô. |
| Patron saint | **Thánh bảo trợ** khi chỉ vị thánh được tôn làm người bảo trợ cho một quốc gia hoặc cộng đồng. |
| Feast day | **Ngày lễ kính** khi chỉ ngày phụng vụ dành để tưởng niệm một vị thánh; phân biệt với lễ hội dân gian. |
| Master mason | **Thợ cả xây nề** khi chỉ người thợ bậc cao phụ trách hoặc giám sát công việc xây dựng bằng đá. |
| Stannary Law | **Luật Stannary**; giữ tên riêng của hệ thống luật và quy chế áp dụng cho thợ mỏ thiếc tại Cornwall và Devon. |
| Tinner | **Thợ mỏ thiếc** khi chỉ người khai thác thiếc thuộc cộng đồng chịu quy chế Stannary. |
| Chief Warden | **Chánh quan giám sát** khi chỉ chức quan đứng đầu cơ chế giám sát và tài phán đối với thợ mỏ thiếc. |
| Legal jurisdiction | **Quyền tài phán** khi chỉ thẩm quyền xét xử một cá nhân hoặc vụ việc. |
| Judiciary courts | **Tòa án tư pháp** khi chỉ các cơ quan xét xử được thiết lập trong hệ thống Stannary. |
| Immunity (from other courts) | **Quyền miễn trừ tài phán** khi chỉ việc một nhóm người không thuộc thẩm quyền xét xử của các tòa án thông thường khác. |
| Charter of Liberties | **Hiến chương về các quyền tự do** khi chỉ văn kiện ban cấp các quyền và đặc miễn pháp lý cho một cộng đồng; *Charter* vẫn dịch là **Hiến chương** trong ngữ cảnh văn kiện ban cấp quyền. |


## 26. Quyết định thuật ngữ – England flavor, events 66–73 (đã Approved) — bổ sung từ PR #132

Phạm vi: `source/events/DHE/flavor_eng_l_english.yml`. Các thuật ngữ thuộc thiết chế pháp lý của thợ mỏ thiếc, lịch sử văn học và triết học Trung đại, địa lý hàng hải, luật huy hiệu và xung đột quyền lực giữa quân chủ với giới quý tộc.

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Stannary Court | **Tòa án Stannary** khi chỉ thiết chế pháp lý và hành chính dành cho cộng đồng thợ mỏ thiếc tại Cornwall và Devon. |
| Commercialization | **Thương mại hóa** khi chỉ quá trình hoạt động sản xuất hoặc khai thác ngày càng vận hành theo cơ chế thương mại. |
| Occam's Razor | **Dao cạo Occam**, nguyên tắc ưu tiên lời giải thích đơn giản nhất có đủ sức giải thích hiện tượng. |
| Philological studies | **Bác ngữ học** khi chỉ lĩnh vực nghiên cứu ngôn ngữ, văn bản và lịch sử ngôn ngữ theo truyền thống philology. |
| Patron (scholar) | **Người bảo trợ** khi chỉ cá nhân hỗ trợ học giả hoặc người sáng tác bằng nguồn lực và sự hậu thuẫn. |
| Separation of Church and State | **Sự tách biệt Giáo hội và Nhà nước** khi chỉ nguyên tắc phân định thiết chế tôn giáo với quyền lực nhà nước. |
| Silting | **Sự bồi lắng** khi chỉ quá trình trầm tích tích tụ làm nông luồng lạch hoặc cửa cảng. |
| Coat of arms | **Gia huy** khi chỉ biểu trưng huy hiệu gắn với một cá nhân hoặc gia tộc. |
| Armorial bearings | **Huy hiệu** khi chỉ các biểu trưng và dấu hiệu huy chương; có thể chỉ hệ thống huy hiệu nói chung. |
| Formal complaint | **Đơn khiếu nại chính thức** khi chỉ văn bản khởi xướng việc phân xử tranh chấp. |
| Monetary settlement | **Khoản dàn xếp bằng tiền** khi chỉ khoản tiền dùng để giải quyết tranh chấp thay cho phán quyết theo hướng phân xử một bên. |
| Lords Appellant | **Nhóm Lãnh chúa Kháng cáo**, tên gọi nhóm quý tộc đối lập với các cận thần của Richard II; không hiểu là một cơ quan xét xử. |
| Appeal (medieval legal procedure) | **Thủ tục truy tố** trong ngữ cảnh pháp lý Trung đại của sự kiện này: thủ tục khởi động việc truy tố người bị cáo buộc, không phải kháng cáo bản án theo nghĩa hiện đại. |
| Nepotism | **Chủ nghĩa gia đình trị** khi chỉ việc ưu ái, trao chức vụ hoặc quyền lợi cho thân thuộc. |
| Peers (Parliament) | **Các quý tộc** khi chỉ những thành viên quý tộc có địa vị trong Nghị viện. |
| Merciless Parliament | **Nghị viện Tàn nhẫn**, tên gọi lịch sử của kỳ họp Nghị viện dưới triều Richard II. |


## 29. Quyết định thuật ngữ – England flavor (events 91–96)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Tripartite Indenture | **Khế ước Tam phân** – văn kiện thỏa thuận phân chia lãnh thổ thành ba phần; phân biệt với Treaty → Hiệp ước. |
| Lector | **Giảng sư** – người đảm nhiệm việc giảng dạy trong môi trường học thuật hoặc tôn giáo thời Trung đại. |
| Glazier | **Thợ lắp kính** – người gia công và lắp kính; phân biệt với stained glass artist → Nghệ nhân kính màu. |
| Saracen (Ottoman context) | **Quân Ottoman** – dùng khi văn cảnh lịch sử xác định rõ đối tượng là lực lượng Ottoman; không áp dụng máy móc cho mọi lần xuất hiện của Saracen. |


## 30. Quyết định thuật ngữ – England flavor (events 97–103)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Common tongue | **Tiếng phổ thông** – ngôn ngữ được đông đảo dân chúng sử dụng; trong sự kiện này đối lập với tiếng Latin của giới giáo sĩ và học giả. |
| Gospel | **Phúc Âm** – lời giảng và giáo huấn về Chúa Kitô; phân biệt với Bible → Kinh Thánh. |
| Remains (human remains) | **Hài cốt** – di hài của người đã khuất. |
| Exhume | **Khai quật hài cốt** – đào hài cốt khỏi nơi chôn cất; diễn đạt đầy đủ đối tượng trong ngữ cảnh này. |
| High Sheriff | **Quan trưởng hạt** – chức vụ công quyền cấp hạt trong lịch sử Anh. |


## 31. Quyết định thuật ngữ – England flavor (events 104–110)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Jinx | **Điềm gở** – lời chỉ người bị cho là đem lại vận rủi; trong event 104 là lời chê bai Margaret Beaufort. |
| Loyalist | **Người trung thành** – người ủng hộ và trung thành với một dòng tộc hoặc phe phái chính trị; không mặc định là quan chức hay quân nhân. |
| Printing press | **Máy in** – thiết bị dùng để in ấn; *printing press shop* trong event 106 diễn đạt là **xưởng in**. |
| Cause célèbre | **Vụ việc gây chấn động** – sự việc gây tranh cãi và thu hút sự chú ý rộng rãi của công chúng; trong event 110 chỉ cuộc hôn nhân gây tranh cãi của Edward IV và Elizabeth Woodville. |



## 32. Quyết định thuật ngữ – England flavor (events 111–117)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Chaplain | **Tuyên úy** – giáo sĩ đảm nhiệm việc phụng sự hoặc cố vấn tôn giáo; trong event 114 chỉ Thomas Wolsey khi còn là giáo sĩ cấp thấp. |
| Lowborn | **Xuất thân bình dân** – chỉ người không thuộc tầng lớp quý tộc; diễn đạt theo xuất thân, không biến thành danh xưng hay tầng lớp xã hội cố định. |
| Forced loans | **Các khoản vay cưỡng bức** – khoản tiền chính quyền buộc thần dân hoặc chủ thể trong nước cho vay; phân biệt với khoản vay tự nguyện. |
| Oath of Supremacy | **Lời thề Quyền tối cao** – lời tuyên thệ buộc thần dân công nhận quyền tối cao của quân chủ đối với Giáo hội Anh. |
| Supreme Governor | **Thống quản Tối cao** – danh xưng của quân chủ với tư cách người đứng đầu tối cao Giáo hội Anh; không dịch thành chức vụ giáo sĩ. |
| Supremacy (ecclesiastical authority) | **Quyền tối cao** – quyền tối cao của quân chủ đối với Giáo hội trong bối cảnh Cải cách Anh; phân biệt với *Supremacy* trong quan hệ giữa các quốc gia → **Quyền bá chủ**. |

Ghi chú: trong event 111, cụm *special subsidy tax* được diễn đạt tự nhiên là **thuế đặc biệt** trong câu lựa chọn, không thiết lập một mục glossary riêng vì đây là cách diễn đạt theo câu, không phải thuật ngữ độc lập cần áp dụng xuyên suốt.


## 33. Quyết định thuật ngữ – England flavor (events 118–124)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Field of the Cloth of Gold | **Hội nghị Cánh đồng Vải Vàng** – tên cuộc hội kiến ngoại giao giữa Henry VIII và Francis I năm 1520; dùng đầy đủ khi chỉ sự kiện/hội nghị, không dịch máy móc như một địa danh thông thường. |
| Pilgrimage of Grace | **Khởi nghĩa Ân sủng** – tên cuộc nổi dậy lớn ở miền bắc nước Anh năm 1536; ưu tiên thể hiện bản chất khởi nghĩa, không dịch sát thành một cuộc hành hương. |
| Commoner Petition | **Thỉnh nguyện thư của thường dân** – tên bản yêu sách do những người nổi dậy đệ trình trong Khởi nghĩa Ân sủng. |
| Dissolution of the Monasteries | **Giải thể các tu viện** – chính sách và quá trình giải thể, tịch thu tài sản các tu viện dưới triều Henry VIII; phân biệt với việc phá hủy một tu viện riêng lẻ trong nghĩa vật lý. |
| Parliamentarian | **Nghị sĩ** – thành viên Nghị viện trong bối cảnh chính trị Anh thế kỷ XVI; không dùng nghĩa phe phái Nghị viện trong Nội chiến Anh thế kỷ XVII. |


## 34. Quyết định thuật ngữ – England flavor (events 125–131)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| State religion | **Quốc giáo** khi chỉ tôn giáo được nhà nước chính thức bảo trợ hoặc xác lập. |
| Printmaker | **Nghệ nhân khắc in**; chỉ người tạo bản in bằng kỹ thuật khắc, phân biệt với họa sĩ. |
| Pamphlet | **Ấn phẩm nhỏ**; ấn phẩm in ngắn, thường có tính luận bàn hoặc vận động. Trong ngữ cảnh Holbein, diễn đạt theo chức năng là ấn phẩm nhỏ về tôn giáo nhằm cổ súy Cải cách. |
| Ambassador | **Đại sứ**; đại diện ngoại giao được cử đến triều đình hoặc quốc gia khác. |
| Anamorphosis | **Phép biến dạng phối cảnh**; kỹ thuật tạo hình biến dạng, chỉ hiện ra đúng hình dạng khi nhìn từ góc độ nhất định. |
| Navigator | **Nhà hàng hải**; người có chuyên môn hàng hải và định hướng hải trình. **Pilot → Hoa tiêu** dành cho người dẫn tàu qua luồng lạch hoặc vùng biển cụ thể. |
| Explorer | **Nhà thám hiểm**; người thực hiện hành trình khảo sát, khám phá vùng đất hoặc vùng biển mới. |
| Topographical artist | **Họa sĩ chuyên vẽ địa hình**; người ghi họa cảnh quan, địa thế và công trình theo đặc điểm địa hình thực tế. |

Các thuật ngữ trên được phê duyệt trong batch events 125–131. Phân biệt *Navigator*, *Pilot* và *Explorer* theo chức năng, không dùng thay thế lẫn nhau.


## 35. Quyết định thuật ngữ – England flavor (events 132–138)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Governess (private tutor) | **Nữ gia sư** – người phụ trách giáo dục và dưỡng dục trẻ em trong gia đình quý tộc; dùng mục `Governess (private tutor)`. Nghĩa cai quản lãnh địa giữ **Nữ thống đốc** (mục `Governess`). |
| Ward | **Người được giám hộ** – người được giao cho người khác chăm nom, bảo hộ và chịu trách nhiệm về việc giáo dục. |
| Royal household | **Nội đình** – bộ máy phục vụ quân chủ và các chức vụ thuộc gia đình/quyền gia chủ vương thất; *offices within the royal household* diễn đạt là **các chức vụ trong Nội đình**. |
| Tutor | **Gia sư** – người trực tiếp giảng dạy, thường chuyên về một hoặc nhiều môn học; phân biệt với **Governess (private tutor) → Nữ gia sư**, người phụ trách rộng hơn việc giáo dục và dưỡng dục. |
| Scaffold | **Đoạn đầu đài** – đài dùng để thi hành án tử hình công khai, thường bằng chém đầu trong bối cảnh Anh thời kỳ này. |
| Nunnery | **Tu viện nữ** – cơ sở tu trì dành cho nữ tu; trong event 133 chỉ nơi Mary Tudor có thể bị buộc phải vào tu viện. |
| Naval expert | **Chuyên gia hải quân** – người am hiểu chuyên môn về hoạt động hải quân; không mặc định là một chức vụ quân hàm. |
| Circumnavigate | **Đi vòng quanh thế giới** – hoàn thành hải trình vòng quanh địa cầu. |
| Spanish Main | **Vùng duyên hải thuộc Tây Ban Nha ở Tân Thế giới** – vùng duyên hải và các lãnh thổ Tây Ban Nha quanh Caribe và bờ bắc Nam Mỹ trong cách dùng lịch sử; không thu hẹp thành riêng bờ biển Tây Ban Nha. |
| Hegemony | **Quyền bá chủ** – ưu thế chi phối của một cường quốc đối với các chủ thể khác; trong event 136 chỉ thế bá chủ của Tây Ban Nha tại Tân Thế giới. |
| Raid / Raiding | **Tập kích / hoạt động tập kích** – cuộc tiến công bất ngờ, thường nhằm cướp phá hoặc gây thiệt hại; phân biệt với *Loot/Looted* là hành vi/kết quả chiếm đoạt của cải. |
| Loot / Looted | **Cướp bóc / bị cướp phá** – *Loot* nhấn mạnh việc chiếm đoạt của cải; *Looted* dùng khi địa điểm hoặc tài sản là đối tượng bị cướp phá. Phân biệt với *Raid* là hành động tập kích. |

Ghi chú về *Privateer*: trong event 136 và 138, từ này chỉ **người tư nhân vũ trang được cấp phép** hoạt động dưới sự ủy quyền của một quốc gia; khi chỉ con tàu, dùng **Tàu tư lược** theo mục glossary hiện hành.


## 36. Quyết định thuật ngữ – England flavor (events 139–145)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Spymaster | **Quan mật vụ** – người đứng đầu mạng lưới tình báo và hoạt động mật vụ của quân chủ; không dịch thành gián điệp (chỉ điệp viên cá nhân). |
| Resupply | **Tiếp tế** – bổ sung lương thực, vật tư hoặc hàng hóa cho thuộc địa và lực lượng ở xa. |
| Firm hand | **Bàn tay sắt** – cách cai trị nghiêm khắc, cứng rắn; trong event 140 gắn với việc trấn áp nổi loạn tại Ireland. |
| Chapel Royal | **Nhà nguyện Vương thất** – thiết chế phụng tự gắn với triều đình và quân chủ Anh. |
| Composer | **Nhà soạn nhạc** – người sáng tác âm nhạc; phân biệt với nhạc công/người biểu diễn. |
| Choral works | **Tác phẩm hợp xướng** – sáng tác dành cho dàn hợp xướng. |
| Polyphony | **Phức điệu** – kỹ thuật âm nhạc kết hợp nhiều tuyến giai điệu độc lập; không đồng nhất với thể loại motet. |
| Motet | **Motet** – thể loại hợp xướng phức điệu, giữ tên thể loại và giải nghĩa khi cần. |
| Voice (musical part) | **Bè thanh nhạc** – một tuyến/bè trong kết cấu hợp xướng; với *Spem in alium*, 40 voices là 40 bè được chia thành tám dàn hợp xướng, không phải 40 ca sĩ độc tấu. |
| Soprano / Alto | **Giọng nữ cao / Giọng nữ trầm** – hai bè/loại giọng nữ trong phân chia hợp xướng. |
| Tenor / Baritone / Bass | **Giọng nam cao / Giọng nam trung / Giọng nam trầm** – ba bè/loại giọng nam trong phân chia hợp xướng. |
| Plantation (Ulster context) | **Định cư thuộc địa** – việc đưa dân từ nơi khác đến định cư trên đất bị tịch thu hoặc tái phân chia; không mang nghĩa đồn điền nông nghiệp. |
| Plantation of Ulster | **Cuộc thực dân hóa Ulster** – chương trình định cư có tổ chức do Vương thất Anh hậu thuẫn, gắn với tịch thu và phân chia lại đất đai tại Ulster. |
| Anglicize | **Anh hóa** – làm cho một vùng đất hoặc cộng đồng chịu ảnh hưởng/ngả theo văn hóa và thiết chế Anh. |
| Levant | **Levant (vùng Đông Địa Trung Hải)** – vùng địa lý lịch sử ở phía đông Địa Trung Hải; giữ tên Levant trong tên công ty và địa danh lịch sử. |

Ghi chú: Trong event 141, *voice* ở cụm “original voice” chỉ phong cách/cá tính âm nhạc riêng, không phải thuật ngữ **Bè thanh nhạc**. Thuật ngữ này chỉ áp dụng cho *voice* trong ngữ cảnh cấu trúc hợp xướng của event 142.


## 37. Quyết định thuật ngữ – England flavor (events 147–153)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Bullion | **Kim loại quý dạng thỏi** – vàng hoặc bạc ở dạng thỏi/nguyên liệu dùng để đúc tiền; không nhầm với tiền xu đã lưu hành. |
| Coinage | **Việc đúc tiền** – hoạt động sản xuất tiền xu; nếu source dùng từ này để chỉ hệ thống tiền tệ hoặc tiền xu nói chung, diễn đạt theo ngữ cảnh. |
| Debasement | **Hạ hàm lượng kim loại quý** – giảm tỷ lệ vàng hoặc bạc trong đồng tiền nhưng có thể vẫn giữ nguyên mệnh giá; không đồng nhất với việc tiền mất giá do biến động thị trường. |
| Great Debasement | **Đợt đại hạ giá tiền tệ** – tên gọi sự kiện chính sách hạ hàm lượng kim loại quý trong tiền xu Anh dưới triều Henry VIII; cần giải thích bản chất bằng ngữ cảnh, không hiểu đơn thuần là phá giá tỷ giá. |
| Face value | **Mệnh giá** – giá trị danh nghĩa được ghi nhận của đồng tiền, phân biệt với giá trị kim loại quý thực tế chứa trong đồng tiền. |
| Old Coppernose | Giữ nguyên **Old Coppernose** – biệt danh của Henry VIII, bắt nguồn từ việc lớp bạc trên đồng tiền bị mòn ở phần mũi nhô trong chân dung nhà vua; không dịch sát từng chữ. |
| Triangle Trade | **Thương mại tam giác** – mạng lưới thương mại xuyên Đại Tây Dương nối châu Âu, châu Phi và châu Mỹ; trong event 152 gắn với hoạt động buôn bán nô lệ. |
| Seafarer | **Nhà hàng hải** – người đi biển, có kinh nghiệm hoặc chuyên môn hàng hải; không mặc định là nhà thám hiểm. |
| Naval commander | **Chỉ huy hải quân** – người chỉ huy lực lượng hoặc hoạt động hải quân; phân biệt với chức danh quân hàm cụ thể như Đô đốc. |
| Playing company | **Đoàn kịch** – tổ chức chuyên nghiệp gồm các diễn viên cùng biểu diễn dưới sự bảo trợ hoặc quản lý chung; không dịch là công ty theo nghĩa doanh nghiệp hiện đại. |
| Playhouse | **Nhà hát** – công trình cố định dành cho biểu diễn sân khấu; phân biệt với *stage* là sân khấu hoặc bục diễn. |
| Production (theatrical) | **Vở diễn** – tác phẩm được dàn dựng để biểu diễn; không dùng nghĩa sản xuất công nghiệp. |
| Stage | **Sân khấu** – không gian hoặc bục dành cho diễn xuất; trong câu mời đoàn kịch biểu diễn có thể diễn đạt tự nhiên là “Sân khấu thuộc về các ngươi”. |
| Provisional stage | **Sân khấu tạm** – địa điểm/bục biểu diễn được dựng tạm thời, phân biệt với nhà hát cố định. |

Các thuật ngữ trên được phê duyệt cho events 147–153. Riêng *Debasement* và *Great Debasement* phải giữ rõ sự khác biệt giữa cơ chế hạ hàm lượng kim loại quý trong đồng tiền và tên gọi lịch sử của chính sách dưới triều Henry VIII.


## 38. Quyết định thuật ngữ – England flavor (events 154–160)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Factory (East India context) | **Thương điếm** – cơ sở thương mại của các công ty châu Âu tại châu Á thời kỳ đầu cận đại; không phải nhà máy công nghiệp. |
| Spice Islands | **Quần đảo Gia vị** – tên gọi lịch sử chỉ quần đảo Moluccas, nổi tiếng với các loại gia vị có giá trị cao. |
| Scurvy | **Bệnh scorbut** – bệnh do thiếu vitamin C, thường gặp ở thủy thủ trong những chuyến hải trình dài ngày. |
| Excise tax | **Thuế tiêu thụ nội địa** – thuế đánh vào hàng hóa tiêu thụ trong nước; phân biệt với thuế quan đánh vào hàng nhập khẩu. |
| Treatise | **Luận thuyết** – tác phẩm trình bày có hệ thống về một vấn đề; phân biệt với sách hoặc văn bản thông thường. |
| Proselytizing | **Truyền đạo** – hoạt động vận động người khác cải đạo; trong event 160 là hoạt động truyền bá Công giáo. |
| Incarcerated | **Bị giam giữ** – chỉ tình trạng bị giam, không mặc định người đó đã bị kết án. |
| Enlightened (descriptive) | **Uyên bác** – chỉ người có trí tuệ và hiểu biết sâu rộng; không mặc định thuộc phong trào Khai sáng. |
| Citrus | **Quả có múi** – nhóm trái cây có múi, bao gồm cam, chanh và các loại tương tự. |
| Golden Speech | **Diễn văn Vàng** – tên gọi bài diễn văn Elizabeth I đọc trước Nghị viện năm 1601; dùng như tên riêng của sự kiện lịch sử. |

Các thuật ngữ trên được phê duyệt cho events 154–160. Giữ nguyên nhan đề riêng *Romeo and Juliet*, *De Magnete* và *A Counterblaste to Tobacco*; bản dịch trong văn xuôi có thể giải nghĩa nội dung khi cần.


## 39. Quyết định thuật ngữ – England flavor (events 161–167)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Flight of the Earls | **Cuộc lưu vong của các Bá tước** – sự kiện lịch sử năm 1607, khi các thủ lĩnh và quý tộc Gaelic rời Ireland; không dịch sát thành “chuyến bay”. |
| Wharf (raised-earth structure) | **Bến tàu đắp cao** – kết cấu bến ven sông được đắp cao để nâng công trình khỏi mực nước lũ; diễn đạt đầy đủ theo ngữ cảnh thay vì hiểu là cầu tàu thông thường. |
| Revetment | **Lớp kè gia cố** – lớp vật liệu bảo vệ mái bờ hoặc bờ đất trước xói lở và tác động của nước. |
| Great Contract | **Đại Thỏa ước** – tên riêng của nỗ lực thỏa thuận tài chính giữa James I và Nghị viện; không dịch là “Hợp đồng lớn”. |
| Wardship | **Quyền giám hộ phong kiến** – quyền của quân chủ đối với người thừa kế chưa thành niên và tài sản thừa kế theo chế độ phong kiến. |
| Purveyance | **Quyền trưng dụng cung ứng** – quyền của Vương thất yêu cầu cung cấp hàng hóa, vật tư hoặc dịch vụ cho triều đình; không đồng nhất với quyền giám hộ. |
| Impositions (royal revenue) | **Các khoản thu áp đặt** – những khoản thu do quân chủ đơn phương đặt ra; phân biệt với thuế quan thông thường khi ngữ cảnh yêu cầu. |
| Astrolabe | **Thiên văn bàn** – dụng cụ đo và xác định vị trí thiên thể, từng được sử dụng trong thiên văn học và hàng hải. |
| Sextant | **Kính lục phân** – dụng cụ đo góc, đặc biệt dùng trong hàng hải để xác định vị trí. |
| Tidal surge | **Nước dâng do bão** – hiện tượng nước biển dâng cao bất thường do bão; không phải sóng thần. |
| Mutiny | **Binh biến** – hành động tập thể của thủy thủ hoặc binh lính chống lại quyền chỉ huy; trong event 167 là cuộc binh biến trên tàu. |
| Maroon (verb) | **Bỏ lại nơi hoang vắng** – cố ý bỏ người ở nơi hẻo lánh, không có phương tiện tự trở về; trong event 167 là hành động bỏ Henry Hudson và những người đi cùng tại vịnh Hudson. |

Các thuật ngữ trên được phê duyệt cho events 161–167. Trong event 163, cụm *wharf of raised earth* được diễn đạt là **bến tàu đắp cao**; *revetments* là **lớp kè gia cố**. Hai thành phần không được nhập làm một. Trong event 164, **Đại Thỏa ước** là tên riêng của thỏa thuận lịch sử; *wardship*, *purveyance* và *impositions* là ba khái niệm pháp lý/tài chính riêng biệt.



## 40. Quyết định thuật ngữ – England flavor (events 168–174)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Cotswold Olimpick Games | **Hội thao Cotswold** – lễ hội thể thao dân gian thường niên tại vùng Cotswolds; tránh đồng nhất với Thế vận hội hiện đại. |
| Whitsun | **Lễ Ngũ Tuần** – lễ Kitô giáo diễn ra vào tuần thứ bảy sau Phục Sinh; dùng làm mốc thời gian trong event 168. |
| Shin-kicking | **Môn đá ống chân** – trò thi đấu dân gian trong đó người tham gia đá vào ống chân đối thủ. |
| Masque | **Vũ kịch hóa trang** – loại hình trình diễn cung đình kết hợp thơ, âm nhạc, vũ đạo, hóa trang và cảnh trí sân khấu. |
| Anti-masque | **Màn diễn đối nghịch** – phần trình diễn tương phản với masque chính, thường khắc họa sự hỗn loạn hoặc những thế lực xấu trước khi trật tự được tái lập. |
| Surveyor-General | **Tổng Giám sát Công trình** – chức vụ giám sát các công trình của Vương thất; dùng cho chức danh của Inigo Jones trong event 169. |
| Surveyor of Works | **Quan Giám sát Công trình** – chức vụ giám sát công trình xây dựng của Vương thất; giữ phân biệt với Surveyor-General trong event 174. |
| Tonnage and Poundage | **Thuế trọng tải và thuế trị giá** – hai khoản thuế quan lịch sử: *tonnage* tính theo trọng lượng hoặc dung tích hàng hóa, *poundage* tính theo tỷ lệ giá trị hàng hóa. |
| Customs duties | **Thuế quan** – thuế đánh vào hàng hóa xuất nhập khẩu; phân biệt với Excise tax → Thuế tiêu thụ nội địa. |
| Foot the bill | **Thanh toán chi phí** – thành ngữ chỉ việc chịu trả khoản chi phí. |
| Royal Society | **Hội Hoàng gia** – tên riêng của thiết chế khoa học Anh, không dịch thành cơ quan nhà nước. |


## 41. Quyết định thuật ngữ – England flavor events 175–181 (đã Approved)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| St. Paul's Cathedral | **Nhà thờ Chính tòa Thánh Paul** |
| Great Fire of London | **Đại hỏa hoạn London** |
| Mother church | **Nhà thờ chính tòa** (tránh: nhà thờ mẹ) |
| Parish | **Giáo xứ** |
| Baroque | **Baroque** |
| Court painter | **Họa sĩ cung đình** |
| Van Dyck Beard | **Bộ râu Van Dyck** |
| Goatee | **Râu dê** |
| Mustache | **Ria mép** |
| Clean-shaven | **Cạo nhẵn râu** |
| Wicked Bible | **Kinh Thánh Tội lỗi** |
| Errata | **Lỗi in ấn** |
| Star Chamber | **Tòa án Star Chamber** |
| Freedom of speech | **Tự do ngôn luận** |
| Freedom of the press | **Tự do báo chí** |
| Hudson's Bay Company | **Công ty Vịnh Hudson** |
| Fur trade | **Thương mại da lông** |
| Commercial monopoly | **Độc quyền thương mại** |
| Colonial governor | **Thống đốc thuộc địa** |
| Private investor | **Nhà đầu tư tư nhân** |
| Feasibility | **Tính khả thi** |
| Civilized savage | **Người man di đã được khai hóa** |

Lưu ý: “người man di đã được khai hóa” là cách diễn đạt mang định kiến thực dân trong nguyên tác; giữ sắc thái này như một lời gọi miệt thị được trích dẫn, không xem đó là nhận định của bản dịch. “Kinh Thánh Tội lỗi” là biệt danh của ấn bản năm 1631 có lỗi in nghiêm trọng; “Lỗi in ấn” dùng cho errata, không phải mọi lỗi hiệu đính.


## 42. Quyết định thuật ngữ – England flavor (events 182–188)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| A Fur-ocious Competitor | **Đối thủ đáng gờm trong ngành da lông** – giữ ý chơi chữ fur/ferocious theo hướng tự nhiên, không dịch sát cấu tạo từ. |
| Outcompete | **Cạnh tranh vượt trội** – giành ưu thế trước đối thủ trong hoạt động thương mại. |
| Chart (uncharted area) | **Lập hải đồ** – khảo sát và ghi nhận vùng biển/vùng đất chưa được lập bản đồ trong ngữ cảnh thám hiểm. |
| The Great Compromise | **Đại Thỏa hiệp** – tên riêng của thỏa hiệp chính trị trong event 184; phân biệt với **Great Contract → Đại Thỏa ước** ở event 164. |
| Legislative matters | **Công việc lập pháp** – các vấn đề liên quan đến hoạt động xây dựng và thông qua luật. |
| Cabinet member | **Thành viên Nội các** – thành viên của cơ cấu cố vấn/chính quyền cấp cao; trong event 184 là người đại diện Giáo hội. |
| Puritan | **Người Thanh giáo** – tín đồ thuộc phong trào Thanh giáo trong Giáo hội Anh. |
| Conform (religious) | **Tuân phục giáo luật** – chấp nhận và tuân theo giáo lý, nghi thức cùng quy định của Giáo hội Anh; trong event 185 là sức ép buộc người Thanh giáo tuân theo chuẩn mực giáo hội. |
| Hampton Court Conference | **Hội nghị Hampton Court** – hội nghị tôn giáo được James I triệu tập năm 1604. |
| Book of Common Prayer | **Sách Kinh nguyện Chung** – sách phụng vụ chính thức của Giáo hội Anh. |
| Thirty-Nine Articles | **Ba mươi chín Tín điều** – bản tuyên tín quy định giáo lý và thực hành của Giáo hội Anh. |
| The Great Migration | **Cuộc Đại Di cư** – làn sóng di cư của người Thanh giáo khỏi Anh trong giai đoạn 1620–1640. |
| Exodus (mass emigration) | **Cuộc di cư ồ ạt** – dùng khi chỉ làn sóng đông đảo rời khỏi một quốc gia; không dùng nghĩa Xuất hành trong Kinh Thánh nếu không phải ngữ cảnh tôn giáo. |
| Chartered fleet | **Hạm đội thuê chuyến** – hạm đội được thuê theo hợp đồng để chuyên chở người/hàng; trong event 186 diễn đạt tự nhiên là “thuê bao một hạm đội lớn”. |
| Naval rules and regulations | **Quy chế hải quân** – bộ quy tắc điều chỉnh tổ chức và hoạt động hải quân. |
| Overhaul (naval tactics) | **Cải tổ toàn diện** – thay đổi sâu rộng hệ thống chiến thuật hiện hành. |
| Naval tactics | **Chiến thuật hải quân** – phương thức tổ chức và tiến hành giao chiến trên biển. |
| Infanticide | **Tội sát hại trẻ sơ sinh** – hành vi giết trẻ sơ sinh; trong event 188 là tội danh được cáo buộc. |
| Miscarriage | **Sảy thai** – chấm dứt thai kỳ ngoài ý muốn trước khi thai có khả năng sống độc lập. |
| Fetus | **Thai nhi** – bào thai đang phát triển trong tử cung. |
| Dissection | **Giải phẫu thi thể** – mổ xẻ thi thể để nghiên cứu cấu trúc cơ thể; phân biệt với phẫu thuật trên người sống. |
| Anatomical studies | **Nghiên cứu giải phẫu** – nghiên cứu cấu trúc cơ thể người, trong event 188 thông qua giải phẫu thi thể. |
| Sacrilegious | **Phạm thánh** – hành vi bị xem là xúc phạm điều thiêng liêng hoặc giáo vật. |
| Reprieve (from execution) | **Hoãn thi hành án tử hình** – tạm đình chỉ việc hành quyết; không đồng nghĩa với ân xá hoặc hủy bỏ bản án. |

Ghi chú nguồn: cụm *diseased convicts* trong event 188 có vẻ không phù hợp với ngữ cảnh lịch sử về việc giải phẫu thi thể tử tù. Bản dịch diễn đạt theo ý nghĩa ngữ cảnh là **tử tù sau khi hành quyết**, không sửa đổi tệp nguồn tiếng Anh.


## 43. Quyết định thuật ngữ – England flavor (events 189, 190, 191, 193, 195)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Reprieve (from execution) | **Hoãn thi hành án tử hình** – tạm đình chỉ việc hành quyết; không đồng nghĩa với ân xá hoặc hủy bỏ bản án. |
| Coffeehouse | **Quán cà phê** – nơi tụ họp, trao đổi tin tức và tư tưởng; dùng cho thiết chế quán cà phê ở Anh thời kỳ đầu. |
| Establishment (coffeehouse) | **Cơ sở** khi chỉ chính quán cà phê; **việc mở quán** khi chỉ quá trình thành lập. Phân biệt với Establishment là cơ chế game **Mức vững vàng** và với nghĩa **sự thành lập/thiết lập** trong ngữ cảnh chung. |
| Marionette show | **Tiết mục múa rối** – dùng cách gọi bao quát cho buổi trình diễn Punch and Judy, không tự ý đặc định loại hình rối dây. |
| Puppeteer | **Nghệ nhân múa rối** – người điều khiển rối và trình diễn các nhân vật. |
| Booth (puppet show) | **Sạp diễn rối** – kết cấu nhỏ nơi nghệ nhân điều khiển rối và trình diễn. |
| Slapstick comedy | **Hài hình thể** – lối hài dựa trên hành động cường điệu, va chạm và trò hề trực quan. |
| Continental tour | **Chuyến lưu diễn châu Âu** – chuyến trình diễn lưu động qua các nước thuộc lục địa châu Âu. |
| The Principia | Giữ nhan đề riêng **_Principia_**; trong văn xuôi có thể nêu tên đầy đủ *Philosophiæ Naturalis Principia Mathematica*. |
| Laws of motion | **Các định luật chuyển động** – những định luật Newton trình bày trong *Principia*. |
| Universal gravitation | **Vạn vật hấp dẫn** – học thuyết cho rằng mọi vật có khối lượng đều hút lẫn nhau. |
| Gravity | **Lực hấp dẫn** – lực hút giữa các vật có khối lượng; phân biệt với học thuyết **Vạn vật hấp dẫn**. |
| Masterpiece | **Kiệt tác** – tác phẩm xuất sắc có giá trị nổi bật. |
| The Exclusion Crisis | **Khủng hoảng Loại trừ** – cuộc khủng hoảng chính trị Anh cuối thế kỷ XVII xoay quanh nỗ lực ngăn James, Công tước xứ York, kế vị vì ông theo Công giáo. |
| Oath (public office) | **Lời thề** – lời tuyên thệ bắt buộc theo luật đối với người được cân nhắc bổ nhiệm vào công vụ. |
| Public service | **Công vụ** – hoạt động hoặc chức trách phục vụ nhà nước; trong event 195 là việc đảm nhiệm chức vụ công. |
| Communion | **Lễ hiệp thông** – nghi thức Kitô giáo; trong event 195 là điều kiện tôn giáo được yêu cầu theo luật. |
| Established Church | **Giáo hội chính thức** – Giáo hội được nhà nước công nhận và thiết lập địa vị chính thức. |
| Non-conformist | **Người không tuân phục giáo luật** – người không tuân theo giáo lý, nghi thức hoặc quy định của Giáo hội chính thức. |
| De facto ruler | **Người cai trị trên thực tế** – người nắm quyền cai trị thực tế, dù địa vị pháp lý hoặc danh nghĩa có thể khác. |
| Exclusion (succession) | **Loại trừ** – hành động ngăn một người khỏi quyền kế vị; trong tên khủng hoảng dùng **Khủng hoảng Loại trừ**. |
| Succession process | **Quá trình kế vị** – tiến trình chuyển giao ngôi vị quân chủ hoặc quyền kế thừa. |

Ghi chú nguồn: các lỗi đánh máy trong source của event 190 (*Coffehouse*), event 195 (*has has declined*, *ludicracy*, *parlimanetarians*, *The Exclusion Crisis were*, *deposited*) được hiểu theo ngữ cảnh khi dịch; không sửa tệp source. *Deposited* trong câu cuối được hiểu là *deposed* (bị phế truất).


## 44. Quyết định thuật ngữ – England flavor (events 196, 197, 199)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Restoration Comedy | **Hài kịch thời Phục hoàng** – thể loại hài kịch sân khấu Anh phát triển sau khi các nhà hát được mở cửa trở lại dưới thời Phục hoàng. |
| The English Restoration | **Thời kỳ Phục hoàng Anh** – giai đoạn lịch sử chính trị bắt đầu khi nền quân chủ được khôi phục năm 1660; phân biệt với tên thể loại **Hài kịch thời Phục hoàng**. |
| Sexually explicit language | **Ngôn từ dung tục mang tính tình dục** – cách diễn đạt trực diện hoặc thô tục về tình dục; dùng trong mô tả đặc trưng của thể loại kịch. |
| Journal (scientific) | **Tạp chí khoa học** – ấn phẩm định kỳ chuyên công bố tri thức và nghiên cứu khoa học. |
| Original research articles | **Các bài báo nghiên cứu gốc** – bài báo trình bày kết quả nghiên cứu nguyên bản, không chỉ tổng thuật công trình đã có. |
| Scholarly papers | **Các công trình học thuật** – bài viết nghiên cứu có tính chuyên môn; trong event 199 đặt cạnh bài báo nghiên cứu và khám phá khoa học. |
| Literary role model | **Hình mẫu văn chương** – nhân vật có ảnh hưởng, được xem là tấm gương cho các thế hệ người viết sau này. |
| King's Company | **Đoàn kịch King's Company** – đoàn sân khấu Anh thời Phục hoàng; giữ nguyên tên riêng của đoàn. |
| Royal Printer | **Thợ in Hoàng gia** – người được triều đình bổ nhiệm hoặc giao trách nhiệm in ấn cho hoàng gia. |
| Limited edition | **Ấn bản giới hạn** – ấn phẩm được phát hành với số lượng hạn chế. |
| One-off circulation | **Một đợt phát hành duy nhất** – chỉ một lần phát hành, không hàm ý xuất bản định kỳ; trong source event 199 cụm từ bị đánh máy thành *A one of circulation*, được hiểu theo ngữ cảnh là *a one-off circulation*. |

Ghi chú nguồn: *Philosophical Transactions* là nhan đề riêng của tạp chí, giữ nguyên tiếng Anh. Lỗi đánh máy *critisism* trong historical_info event 197 được hiểu là *criticism*; cụm *A one of circulation* trong event 199 được hiểu theo thuật ngữ đã duyệt là **Một đợt phát hành duy nhất**. Không sửa tệp source.


## 45. Quyết định thuật ngữ – England flavor (events 200–205)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Queen Mother | **Thái hậu** – mẹ của quân chủ đang trị vì; trong event 200 chỉ Isabella, mẹ của Edward III. |
| Royal Touch | **Phép chạm chữa bệnh của quân vương** – nghi lễ quân chủ đặt tay lên người mắc bệnh với niềm tin rằng quyền năng thần thánh có thể chữa lành; không dịch như hành động chạm thông thường. |
| Scrofula | **Bệnh tràng nhạc** – tên gọi lịch sử của bệnh lao hạch, phù hợp với văn cảnh nghi lễ Royal Touch. |
| Bridge warden | **Người giám quản cầu** – người chịu trách nhiệm trông coi, kiểm tra và bảo quản cầu. |
| Haberdashery | **Hiệu đồ may mặc** – cửa hiệu bán các mặt hàng may mặc và phụ liệu. |
| Glover (shop) | **Hiệu găng tay** – cửa hiệu chuyên bán găng tay; phân biệt với *glover* chỉ người thợ làm găng tay. |
| Boutique | **Hiệu buôn sang trọng** – cửa hiệu bán hàng hóa thời thượng, cao cấp; tránh sắc thái quá hiện đại của “cửa hiệu thời trang” trong bối cảnh này. |
| Rags to riches | **Từ nghèo khó trở nên giàu sang** – thành ngữ chỉ sự đổi đời, vươn lên từ cảnh nghèo khó. |
| Experimental science | **Khoa học thực nghiệm** – nghiên cứu khoa học dựa trên thí nghiệm và quan sát. |
| Inverse relationship | **Mối quan hệ tỉ lệ nghịch** – khi một đại lượng tăng thì đại lượng kia giảm theo quan hệ nghịch; trong event 205 chỉ quan hệ giữa áp suất và thể tích khí. |
| Boyle's Law | **Định luật Boyle** – định luật mô tả quan hệ giữa áp suất và thể tích của một lượng khí xác định khi nhiệt độ không đổi. |
| Scientific society | **Hội khoa học** – tổ chức quy tụ học giả và người nghiên cứu nhằm trao đổi, phát triển tri thức khoa học. |

Ghi chú ngữ cảnh: trong event 201, “royal touch” là nghi lễ chữa bệnh gắn với quan niệm quyền lực thiêng liêng của quân chủ; “scrofula” được gọi là **bệnh tràng nhạc** để giữ sắc thái lịch sử. Trong event 203, *haberdasheries*, *glovers* và *boutiques* đều chỉ cửa hiệu trên cầu, không chỉ nghề nghiệp của người bán hàng.


## 46. Quyết định thuật ngữ – England flavor (events 206–211)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Mistress (royal) | **Sủng nhân** – người tình được quân vương sủng ái; phân biệt với Vương hậu. |
| Stage actress | **Nữ diễn viên sân khấu** – diễn viên chuyên biểu diễn trên sân khấu. |
| Stage presence | **Phong thái biểu diễn** – sức cuốn hút và khả năng làm chủ sân khấu. |
| Royal entertainment | **Giải trí trong cung đình** – hoạt động biểu diễn phục vụ quân vương và triều đình. |
| Gadget Wizard | **Bậc thầy chế tác** – cách gọi tán dương nhà phát minh, không dịch sát thành pháp sư. |
| Contraption | **Cỗ máy kỳ lạ** – thiết bị cơ khí độc đáo, chưa phổ biến. |
| Submersible | **Tàu lặn** – phương tiện có thể lặn dưới nước; phân biệt với **Submarine → Tàu ngầm** khi chỉ loại tàu nói chung. |
| Fathom | **Sải** – đơn vị đo chiều sâu; hai đến ba sải trong event 207. |
| Maiden Voyage | **Chuyến hải hành đầu tiên** – chuyến thử nghiệm đầu tiên của phương tiện đường thủy. |
| Frost Fair | **Hội chợ Băng giá** – hội chợ tổ chức trên mặt sông Thames đóng băng. |
| Stall (market) | **Quầy hàng** – quầy bán hàng dựng tại hội chợ. |
| Makeshift bridge | **Cầu tạm** – cây cầu dựng tạm để vượt qua sông đóng băng. |
| Ice skating | **Trượt băng** – hoạt động giải trí trên mặt băng. |
| Sledding | **Trượt xe kéo** – hoạt động trượt bằng xe kéo trên băng. |
| Steam-powered | **Chạy bằng hơi nước** – mô tả thiết bị sử dụng năng lượng hơi nước. |
| Patent (application) | **Bằng sáng chế** – trong câu nộp đơn, diễn đạt là “nộp đơn xin cấp bằng sáng chế”. |
| Pump (machine) | **Máy bơm** – thiết bị dùng để bơm nước. |
| Mine drainage | **Thoát nước hầm mỏ** – việc bơm nước ra khỏi hầm mỏ. |
| Prototype | **Nguyên mẫu** – mẫu thử dùng cho nghiên cứu và cải tiến tiếp theo. |
| Quick wit | **Trí ứng đối lanh lẹ** – khả năng đối đáp nhanh trí của Eleanor Gwyn. |
| Comic performance | **Màn diễn hài** – tiết mục biểu diễn mang tính hài hước. |


## 47. Quyết định thuật ngữ – England flavor (events 212–217)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Union of the Crowns | **Liên hiệp hai Vương miện** – hai vương quốc cùng chung một quân chủ nhưng vẫn duy trì nghị viện và hệ thống pháp luật riêng; phân biệt với việc hợp nhất hoàn toàn hai nhà nước. |
| Joint-stock company | **Công ty cổ phần** – doanh nghiệp huy động vốn bằng việc phát hành cổ phần cho nhiều nhà đầu tư. |
| Share / Shares | **Cổ phần** – phần vốn góp trong công ty; khi nói về giá giao dịch trên thị trường, dùng **giá cổ phiếu**. |
| South Sea Bubble | **Bong bóng South Sea** – tên vụ đầu cơ và sụp đổ tài chính gắn với Công ty South Sea đầu thế kỷ XVIII; giữ nguyên South Sea trong tên riêng. |
| Bailout | **Giải cứu tài chính** – biện pháp can thiệp nhằm cứu một doanh nghiệp hoặc hệ thống khỏi khủng hoảng tài chính. |
| The First Novel | **Cuốn tiểu thuyết đầu tiên** – tên event, không hàm ý khẳng định đây là tiểu thuyết đầu tiên trong lịch sử văn học. |
| Castaway | **Người bị đắm tàu trôi dạt** – người sống sót sau đắm tàu và bị bỏ lại nơi xa xôi. |
| Realistic fiction | **Văn học hư cấu hiện thực** – thể loại hư cấu mô tả đời sống và con người theo hướng gần với thực tế. |
| Spitalfields Riots | **Bạo loạn Spitalfields** – các cuộc bạo loạn của thợ dệt tại khu Spitalfields, London. |
| Handloom weaver | **Thợ dệt thủ công** – người dệt vải bằng khung cửi vận hành thủ công, phân biệt với lao động vận hành máy dệt cơ giới. |
| Penal colony | **Thuộc địa lưu đày** – lãnh thổ dùng để đưa người bị kết án đến lưu đày. |
| Gin Craze | **Cơn sốt rượu gin** – thời kỳ tiêu thụ gin quá mức và kéo theo nhiều hệ lụy xã hội tại Anh. |
| Gin Act | **Đạo luật Gin** – tên gọi đạo luật điều tiết việc sản xuất và buôn bán gin. |
| Licensing fees | **Phí cấp phép** – khoản phí phải nộp để được cấp phép hoạt động. |
| Liquor | **Rượu mạnh** – đồ uống có cồn chưng cất; trong event 217 chỉ các loại rượu mạnh nhập khẩu. |
| Bevvy / Bevvies | **Rượu chè** – khẩu ngữ chỉ đồ uống có cồn; trong lựa chọn *Let them have their bevvies* dùng câu **Cứ để mặc họ chè chén** để giữ sắc thái xuề xòa, xem nhẹ hậu quả. |

Ghi chú: trong event 212, *Union of the Crowns* chỉ việc James VI của Scotland kế vị ngai vàng Anh năm 1603, không phải sự hợp nhất chính trị hoàn chỉnh năm 1707. Trong events 213–215, phân biệt vốn góp (*shares*) với giá giao dịch của cổ phần (*share price*). Trong event 217, *bevvies* là khẩu ngữ có sắc thái thân mật và hơi xuề xòa; bản dịch lựa chọn cần giữ sắc thái ấy thay vì dùng thuật ngữ trang trọng.


## 48. Quyết định thuật ngữ – England flavor (events 218–223)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| The Dining Club / Dining Club | **Câu lạc bộ văn chương** – hội nhóm quy tụ các nhân vật văn chương và trí thức để đàm luận; không dịch sát theo hoạt động dùng bữa. |
| Grand stylist painter | **Họa sĩ theo Đại Phong cách** – họa sĩ theo truyền thống Grand Style / Grand Manner trong hội họa. |
| Intellectual figures | **Giới trí thức** – những nhân vật có ảnh hưởng trong đời sống tư tưởng và học thuật. |
| Bow Street Runners | **Lực lượng tuần tra Bow Street** – tổ chức thực thi pháp luật sơ kỳ tại London; giữ nguyên địa danh Bow Street. |
| Law enforcement | **Thực thi pháp luật** khi chỉ chức năng; **lực lượng chấp pháp** khi chỉ tổ chức hoặc lực lượng. |
| Constable | **Viên cảnh binh** – chức danh viên chức tuần tra, giữ gìn trị an. |
| Vigilante squad | **Đội tuần tra tự phát** – nhóm tự đứng ra tuần tra, không phải lực lượng công quyền chính thức. |
| Jenny Spinner Riots | **Bạo loạn máy kéo sợi Jenny** – tên gọi các cuộc phản kháng của thợ dệt trước máy móc; trong historical info có thể chú giải là Bạo loạn Luddite. |
| Stocking frame | **Máy dệt kim khung** – máy dệt kim dùng để sản xuất bít tất, không đồng nhất với khung cửi dệt vải thông thường. |
| Sabotage | **Phá hoại** – hành vi cố ý phá hỏng máy móc hoặc cản trở hoạt động sản xuất. |
| Naval officer | **Sĩ quan hải quân** – quân nhân thuộc hệ thống chỉ huy hải quân. |
| Own command | **Quyền chỉ huy riêng** – quyền được giao một đơn vị hoặc lực lượng để trực tiếp chỉ huy. |
| Trigger-happy | **Hiếu chiến, dễ nổ súng** – mô tả người có khuynh hướng sử dụng vũ lực và nổ súng quá dễ dàng. |

Ghi chú: trong event 218, *The Dining Club* là hội nhóm văn chương và trí thức, không phải câu lạc bộ chỉ chuyên dùng bữa. Cụm source *Grand stylist painter* được hiểu theo truyền thống hội họa Grand Style / Grand Manner; lỗi chính tả *pompeus* trong source được diễn đạt theo nghĩa *pompous* là “phô trương, khoa trương”. Event 221 phân biệt chức năng *law enforcement* với lực lượng thực thi chức năng đó. Event 222 dùng *stocking frame* cho máy dệt kim khung và *sabotage* cho hành vi phá hoại máy móc. Event 223 dùng *own command* theo nghĩa quyền được giao quyền chỉ huy riêng; *trigger-happy* mang sắc thái chê trách một người dễ nổ súng.


## 49. Quyết định thuật ngữ – England flavor (events 224–229, đã Approved)

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Common Sense | Giữ nguyên nhan đề tiếng Anh của tác phẩm Thomas Paine; trong câu có thể dùng “tác phẩm *Common Sense*”. |
| Rights of Man | Giữ nguyên nhan đề tiếng Anh của tác phẩm Thomas Paine; trong câu có thể dùng “tác phẩm *Rights of Man*”. |
| Seditious libel | **Tội phỉ báng kích động phản loạn** – tội danh lịch sử liên quan đến việc công bố nội dung bị xem là phỉ báng và kích động chống chính quyền; phân biệt với hành vi kích động phản loạn nói chung. |
| Sedition | **Tội kích động phản loạn** – hành vi hoặc cáo buộc kích động chống chính quyền; không mặc nhiên hàm ý có yếu tố phỉ báng bằng văn bản. |
| Radical influencer | **Nhà tư tưởng cấp tiến** – chỉ người có tư tưởng cấp tiến và khả năng cổ súy thay đổi chính trị – xã hội; tránh cách dịch hiện đại “người có ảnh hưởng”. |

Ghi chú: Các nhan đề *Common Sense* và *Rights of Man* được giữ nguyên tiếng Anh. Phân biệt **Seditious libel** với **Sedition** để không làm mất yếu tố phỉ báng trong tội danh thứ nhất.


## 50. Quyết định thuật ngữ – England flavor (events 230–235, đã Approved)

Phạm vi: source/events/DHE/flavor_eng_l_english.yml. Các cách dịch sau được duyệt theo ngữ cảnh phát minh công nghiệp, thương mại trà, quản lý gia đình và căng thẳng tại các thuộc địa Bắc Mỹ.

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Housekeeper (domestic management) | **Người nội trợ** khi chỉ người quán xuyến việc nhà và quản lý sinh hoạt gia đình; không mặc định là người làm công trong gia đình. |
| Housewife (domestic role) | **Người nội trợ**; dùng cách gọi trung tính, không nhấn mạnh tình trạng hôn nhân. |
| Acquitted (legal verdict) | **Được tuyên trắng án** khi tòa án tuyên bị cáo không có tội; không đồng nhất với được miễn truy tố. |
| Mild sentence (legal penalty) | **Hình phạt nhẹ** khi bản án có mức trừng phạt không nghiêm khắc; không diễn đạt thành được miễn tội. |
| De-escalate tensions | **Xoa dịu căng thẳng** khi chỉ hành động làm giảm mức độ đối đầu chính trị hoặc xã hội. |
| Burden of taxation | **Gánh nặng thuế khóa** khi nói về áp lực thuế mà cư dân phải chịu. |
| Propaganda machine | **Bộ máy tuyên truyền** khi chỉ hoạt động tuyên truyền có tổ chức của chính quyền hoặc một phe phái. |
| Exclusive patent | **Bằng độc quyền sáng chế** khi chỉ quyền độc quyền khai thác một phát minh được cấp bằng. Phân biệt với hành động nộp đơn xin cấp bằng sáng chế. |

Nhan đề The Experienced English Housekeeper được dịch là **Người nội trợ Anh giàu kinh nghiệm**. Trong ngữ cảnh tác phẩm của Elizabeth Raffald, housekeeper nói đến người quán xuyến gia đình và am hiểu việc nội trợ, không phải chức danh người làm công quản gia.


## 51. Quyết định thuật ngữ – England flavor (events 236–241, đã Approved)

Phạm vi: `source/events/DHE/flavor_eng_l_english.yml`. Các thuật ngữ dưới đây được duyệt theo ngữ cảnh vận chuyển tù nhân đến Australia, tội phạm tại London, luật lao động, cổ vật Ai Cập, kỹ thuật xây dựng và bạo loạn tôn giáo cuối thế kỷ XVIII.

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Convict | **Tù nhân bị kết án** – người đã bị kết án và bị giam giữ hoặc đưa đi lưu đày; phân biệt với cách gọi chung “tội phạm”. |
| Rehabilitate (convicts) | **Cải hóa** – nói về mục tiêu giúp người bị kết án hoàn lương và trở lại đời sống xã hội. |
| The First Fleet | **Hạm đội Thứ Nhất** – tên riêng của đoàn 11 con tàu đưa tù nhân và người định cư Anh đến Australia năm 1787; viết hoa các thành tố chính, không cần định dạng nhấn mạnh. |
| The London Monster | **Quái Nhân London** – biệt danh của kẻ tấn công phụ nữ tại London trong thập niên 1780. |
| Fondle | **Sờ mó** – hành vi đụng chạm thân thể mang tính quấy rối trong ngữ cảnh sự kiện. |
| Lewd comments | **Lời lẽ dâm tục** – lời nói khiếm nhã có nội dung tình dục. |
| Collectively bargain | **Thương lượng tập thể** – người lao động cùng liên kết để đàm phán tiền công và điều kiện làm việc. |
| Trade union | **Nghiệp đoàn** – tổ chức tập hợp người lao động để bảo vệ quyền lợi; không dùng “công đoàn” trong bản địa hóa này. |
| Trade unions law | **Luật về nghiệp đoàn** – tên nhóm luật trong game; giữ cách gọi phân biệt với bản thân tổ chức nghiệp đoàn. |
| The Combination Act | **Đạo luật Cấm các Nghiệp đoàn** – tên gọi theo chức năng của đạo luật hạn chế và hình sự hóa hoạt động liên kết có tổ chức của người lao động. |
| The Rosetta Stone | **Bia đá Rosetta** – cổ vật có văn khắc bằng ba hệ chữ/ngôn ngữ, giúp giải mã chữ tượng hình Ai Cập. |
| Pictorial symbols | **Ký hiệu hình vẽ** – mô tả trung tính các ký hiệu có dạng hình ảnh trong source; không tự xác định chúng là chữ tượng hình trước khi được giải mã. |
| The Iron Bridge | **Cầu Sắt** – tên riêng cây cầu gang đúc lịch sử tại Shropshire. |
| Cast iron | **Gang đúc** – vật liệu gang được đúc thành cấu kiện; phân biệt với sắt rèn. |
| Borough (London urban district) | **Quận** – đơn vị/khu vực đô thị tại London trong ngữ cảnh sự kiện; tránh “khu phố” vì quá hẹp. |
| The Gordon Riots | **Bạo loạn Gordon** – tên sự kiện nổi dậy chống Công giáo và chống chính quyền tại London năm 1780. |
| Anti-Catholic sentiment | **Tâm lý bài Công giáo** – thái độ thù địch đối với người Công giáo và việc nới lỏng các hạn chế áp đặt lên họ. |

Ghi chú: “Hạm đội Thứ Nhất” được viết hoa như tên riêng lịch sử, không dùng in nghiêng hoặc in đậm trong chuỗi game. “Đạo luật Cấm các Nghiệp đoàn” làm rõ đối tượng bị cấm, tránh tên gọi quá chung chung. “Ký hiệu hình vẽ” giữ đúng mức độ tri thức của văn bản sự kiện, không suy diễn thành chữ tượng hình Ai Cập. “Quận” được chọn cho *boroughs* trong London, thay vì “khu phố”.



## 52. Quyết định thuật ngữ – England flavor (events 242–247, đã Approved)

Phạm vi: `source/events/DHE/flavor_eng_l_english.yml`. Các thuật ngữ sau được duyệt theo ngữ cảnh tranh chấp thuộc địa Anh, sinh hoạt trí thức và giáo dục của phụ nữ, thảm họa công nghiệp tại London, cùng văn học Anh cuối thế kỷ XVIII.

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| The Gaspee Affair | **Vụ việc Gaspee** – tên sự kiện liên quan đến việc dân định cư thuộc địa đốt tàu tuần tra hải quan Gaspee. |
| Customs schooner | **Tàu buồm tuần tra hải quan** – tàu buồm nhỏ được sử dụng để tuần tra và thực thi quy định hải quan, thương mại. |
| Sovereignty | **Chủ quyền** – quyền tối cao của quốc gia đối với lãnh thổ và việc cai trị. |
| Rule of law | **Pháp quyền** – nguyên tắc quyền lực công phải được thực thi theo pháp luật. |
| Petition | **Thỉnh nguyện thư** – văn bản chính thức trình lên chính quyền để bày tỏ nguyện vọng hoặc yêu cầu. |
| Olive Branch Petition | **Thỉnh nguyện thư Cành Ô liu** – tên riêng của bản thỉnh nguyện thuộc địa gửi Anh năm 1775, thể hiện mong muốn hòa giải. |
| Statesman | **Chính khách** – người có vai trò và uy tín trong hoạt động chính trị, công vụ. |
| Estate (landed property) | **Điền trang** – bất động sản hoặc khu đất thuộc sở hữu của một gia đình; phân biệt với **Estate → Đẳng cấp** trong cơ chế xã hội của game. |
| Literary gathering | **Buổi hội họp văn chương** – cuộc gặp gỡ quy tụ người viết, nghệ sĩ và học giả để trao đổi học thuật, văn chương. |
| Blue Stockings Society | **Hội Tất Xanh** – hội trí thức và văn chương do Elizabeth Montagu tổ chức, thúc đẩy giáo dục và sự tham gia của phụ nữ. |
| Salonnière | **Nữ chủ nhân salon văn chương** – người phụ nữ chủ trì các buổi hội họp trí thức, văn chương tại tư gia. |
| Equal education opportunities | **Cơ hội giáo dục bình đẳng** – nhấn mạnh quyền tiếp cận giáo dục bình đẳng cho phụ nữ. |
| Intellectual endeavors | **Hoạt động trí tuệ** – các hoạt động như đọc sách, viết lách và trao đổi học thuật. |
| The London Beer Flood | **Trận lụt bia London** – tên thảm họa vỡ bồn chứa bia tại London năm 1814. |
| Vat | **Thùng chứa lớn** – bồn/thùng dung tích lớn dùng để chứa chất lỏng; trong sự kiện này là bia. |
| Brewery | **Nhà máy bia** – cơ sở sản xuất bia. |
| Act of God | **Sự kiện bất khả kháng** – thuật ngữ pháp lý chỉ sự kiện ngoài khả năng kiểm soát, không quy trách nhiệm hình sự cho chủ thể liên quan. |
| Pseudonym | **Bút danh** – tên giả được tác giả dùng khi công bố tác phẩm. |
| Marriage market | **Thị trường hôn nhân** – cách nói phê phán về những quy tắc và áp lực xã hội chi phối việc tìm kiếm hôn phối. |
| The Timeless Lady | **Người phụ nữ vượt thời gian** – nhan đề sự kiện gợi đến nữ văn sĩ Jane Austen và sức sống lâu bền của tác phẩm. |
| Page-turner | **Tác phẩm cuốn hút** – tác phẩm khiến độc giả muốn đọc tiếp; không dịch sát nghĩa đen “lật trang”. |
| Pride and Prejudice | **Kiêu hãnh và định kiến** – nhan đề tiếng Việt thông dụng của tiểu thuyết Jane Austen. |

Ghi chú: **Estate (landed property)** là điền trang, không thay thế mục **Estate → Đẳng cấp** đã có trong glossary. “Hội Tất Xanh” được dùng nhất quán cho Blue Stockings Society; “salonnière” chỉ nữ chủ nhân tổ chức salon văn chương, không phải người tham dự thông thường. “Sự kiện bất khả kháng” giữ sắc thái pháp lý của *Act of God* trong phần historical info về Trận lụt bia London.


## 53. Quyết định thuật ngữ – England flavor (events 248–250, đã Approved)

Phạm vi: `source/events/DHE/flavor_eng_l_english.yml`. Các thuật ngữ dưới đây được duyệt theo ngữ cảnh y học thế kỷ XVIII, nghệ thuật chân dung và quyền tối cao của quân chủ đối với Giáo hội Anh.

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Cowpox | **Bệnh đậu bò**, phân biệt với *Smallpox* (**Bệnh đậu mùa**); không dịch cả hai thành một tên bệnh chung. |
| Vaccination | **Chủng ngừa** khi chỉ phương pháp tạo miễn dịch bằng cách đưa tác nhân gây bệnh đậu bò vào cơ thể để phòng bệnh đậu mùa. |
| Physician | **Thầy thuốc** trong văn cảnh lịch sử; tránh sắc thái nghề nghiệp hiện đại của một số cách gọi khác. |
| Portraitist | **Họa sĩ chân dung**; *Portraiture* → **Nghệ thuật vẽ chân dung**. |
| Patronage (arts) | **Sự bảo trợ** khi chỉ việc hỗ trợ nghệ sĩ hoặc hoạt động nghệ thuật; phân biệt *Patronage* trong tài chính/kinh doanh → **Tài trợ**. |
| Industrial Painter | **Họa sĩ theo lối công nghiệp** trong sự kiện này, chỉ mô hình sản xuất tranh chân dung theo quy trình khuôn mẫu để tăng tốc độ thực hiện. |
| Act of Supremacy | **Đạo luật Quyền tối cao**, chỉ đạo luật xác lập quân chủ là người đứng đầu tối cao của Giáo hội tại Anh. |




## 54. Quyết định thuật ngữ – England flavor (các khóa còn thiếu đã Approved)

Phạm vi: các khóa rải rác trong `source/events/DHE/flavor_eng_l_english.yml`, ngoài chuỗi event 1–250 đã rà soát. Các thuật ngữ dưới đây được duyệt theo ngữ cảnh chính trị Anh cuối thời Trung đại, thương mại, khoa học, văn hóa và Cách mạng Công nghiệp.

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Suppressing Heresy | **Trấn áp dị giáo** – hành động của chính quyền nhằm ngăn chặn hoặc đàn áp giáo thuyết bị coi là dị giáo. |
| Birth of Blanche of Lancaster | **Sự ra đời của Blanche xứ Lancaster** – tên sự kiện; giữ nguyên tên riêng Blanche và dòng tộc Lancaster. |
| Supporters of the rebellious Lords | **Những người ủng hộ các Lãnh chúa nổi loạn** – chỉ những người đứng về phía nhóm lãnh chúa nổi loạn, không dùng làm tên gọi của bản thân nhóm. |
| Lollard Rebels | **Phiến quân Lollard** – chỉ lực lượng nổi dậy thuộc phong trào Lollard. |
| Restricted Wine/Wool/Fur Import | **Hạn chế nhập khẩu rượu vang/len/da lông thú** – nhãn modifier chỉ biện pháp hạn chế nhập khẩu, không mặc định là lệnh cấm hoàn toàn. |
| Restricted Cloth/Fine Cloth Export | **Hạn chế xuất khẩu vải/vải cao cấp** – nhãn modifier chỉ biện pháp hạn chế xuất khẩu. |
| Trade Impaired | **Thương mại bị đình trệ** – tình trạng hoạt động thương mại bị gián đoạn hoặc suy giảm. |
| Supporters of Henry Tudor | **Những người ủng hộ Henry Tudor** – chỉ lực lượng chính trị ủng hộ Henry Tudor. |
| Pilgrimage of Grace Rebellion | **Cuộc nổi dậy Hành hương Ân sủng** – tên cuộc nổi dậy tại miền Bắc nước Anh năm 1536; giữ cấu trúc tên lịch sử. |
| The antiscorbutic effects of citrus juice | **Tác dụng chống bệnh hoại huyết của nước ép cam quýt** – phát hiện liên quan đến việc phòng bệnh hoại huyết cho thủy thủ. |
| Tobacco Imports Banned / Taxed Tobacco | **Cấm nhập khẩu thuốc lá / Đánh thuế thuốc lá** – phân biệt biện pháp cấm nhập khẩu với biện pháp đánh thuế. |
| Compensating For Tobacco Addiction | **Bù đắp tác động của chứng nghiện thuốc lá** – diễn đạt ý bù đắp hệ quả của chứng nghiện, không phải chữa khỏi nghiện. |
| Popularization of Tobacco | **Sự phổ biến của thuốc lá** – chỉ quá trình thuốc lá ngày càng được sử dụng rộng rãi. |
| The Angel Coffee House | **Quán cà phê Thiên Thần** – tên cơ sở kinh doanh cà phê lịch sử tại Oxford. |
| Opposed Parliament | **Chống đối Nghị viện** – nhãn modifier chỉ lập trường đối kháng với Nghị viện. |
| Philosophical Transactions of the Royal Society | **Giữ nguyên nhan đề tiếng Anh** – tên riêng của tập san khoa học do Hội Hoàng gia xuất bản. |
| Capetian Queen Mother | **Thái hậu nhà Capet** – chỉ hoàng thái hậu thuộc dòng tộc Capet; không dịch tên dòng tộc. |
| London Bridge — Wood and Clay / Iron and Stone / Silver and Gold | **Cầu London — Gỗ và đất sét / Sắt và đá / Bạc và vàng** – các phương án vật liệu tu sửa cầu. |
| Rumored To Be Paved With Gold / Actually Paved With Gold | **Bị đồn là lát bằng vàng / Thực sự được lát bằng vàng** – phân biệt lời đồn với tình trạng thực tế. |
| Cost of Paving With Gold | **Chi phí lát đường bằng vàng** – chi phí của việc lát đường bằng vàng trong câu chuyện dân gian. |
| Influential Figure / Absence of Influential Figure | **Nhân vật có ảnh hưởng / Sự vắng mặt của nhân vật có ảnh hưởng** – chỉ vai trò của một nhân vật có ảnh hưởng trong đời sống sân khấu; source có lỗi chính tả *Absense*, không sửa key. |
| Rampant Crime | **Tội phạm tràn lan** – tình trạng tội phạm gia tăng và phổ biến. |
| Improved Working Conditions for Cloth Makers | **Cải thiện điều kiện làm việc của thợ dệt** – chỉ điều kiện lao động của người làm nghề dệt. |
| Water Frame | **Khung kéo sợi dùng sức nước** – máy kéo sợi vận hành bằng năng lượng nước, gắn với Richard Arkwright. |
| Disgruntled Factory Workers | **Công nhân nhà máy bất mãn** – chỉ công nhân bất bình trước điều kiện lao động và chính sách của giới chủ. |
| Modernized Textile/Food Production | **Hiện đại hóa sản xuất dệt may / lương thực** – nhãn modifier chỉ việc hiện đại hóa các lĩnh vực sản xuất tương ứng. |
| Iron Bridge Construction / The Iron Bridge has been Built | **Xây dựng Cầu Sắt / Cầu Sắt đã được xây dựng** – tên công trình lịch sử tại Ironbridge; viết hoa như tên riêng. |
| The Gordon Riots | **Bạo loạn Gordon** – tên cuộc bạo loạn chống Công giáo tại London năm 1780. |
| Oppressing Catholic Population | **Đàn áp dân cư Công giáo** – source viết sai *Opressing*; giữ nguyên key và dịch theo nghĩa dự định. |
| Protestant Association | **Hiệp hội Tin Lành** – tổ chức chính trị – tôn giáo gắn với phong trào chống Công giáo tại Anh. |
| Stannary Law | **Luật Stannary** – hệ thống luật và quyền tài phán đặc thù liên quan đến hoạt động khai thác thiếc tại Cornwall và Devon; giữ nguyên tên riêng Stannary. |
| The Epiphany Prequel | **Tiền truyện Lễ Hiển Linh** – nhãn biến sự kiện, không phải tên một tác phẩm độc lập. |
| The Cornish Rebellion | **Cuộc nổi dậy Cornwall** – chỉ cuộc nổi dậy tại Cornwall. |
| Sir Francis Drake's Plundered Treasure / Sir Francis Drake's Raids are Ongoing | **Kho báu cướp được của Sir Francis Drake / Các cuộc càn quét của Sir Francis Drake vẫn tiếp diễn** – giữ nguyên tên riêng Sir Francis Drake. |
| Restoration Comedy Theatre is Permitted | **Sân khấu hài kịch Phục hưng được phép hoạt động** – chỉ việc cho phép loại hình sân khấu hài kịch thời kỳ Phục hưng Anh. |
| Spinning Jenny | **Máy kéo sợi Jenny** – máy kéo sợi nhiều suốt chỉ gắn với Cách mạng Công nghiệp. |
| Samuel Pepys Diary Entries | **Các ghi chép nhật ký của Samuel Pepys** – chỉ các mục ghi chép trong nhật ký của Samuel Pepys. |
| James Lancaster Exists / James Lancaster Leads the Expedition | **James Lancaster hiện diện / James Lancaster chỉ huy đoàn thám hiểm** – tooltip xác định sự hiện diện và vai trò chỉ huy của nhân vật. |
| Ruling Commission of England Established | **Ủy ban Cai trị Anh được thành lập** – chỉ việc thành lập thiết chế cai trị được đề cập trong sự kiện Lords Appellant. |
| The Experienced English Housekeeper | **Người nội trợ Anh giàu kinh nghiệm** – nhan đề ấn phẩm, đã duyệt trong nhóm sự kiện trước; ghi nhận bổ sung để chuẩn hóa glossary. |

Ghi chú: các tên riêng và nhan đề được giữ nguyên khi có giá trị nhận diện lịch sử. Lỗi chính tả trong source như *Absense* và *Opressing* không được sửa ở key; glossary ghi dạng tiếng Anh chuẩn và nêu rõ dạng lỗi để tránh tái tạo lỗi trong nội dung dịch.


## 56. Quyết định thuật ngữ – Ireland flavor (đã Approved)

Phạm vi: `source/events/DHE/flavor_ire_l_english.yml`. Các thuật ngữ dưới đây được phê duyệt cho ngữ cảnh lịch sử Ireland trong tệp này.

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Bard | **Thi sĩ**; trong ngữ cảnh Ireland trung đại, chỉ người sáng tác và ngâm/xướng thơ, thường phụng sự thủ lĩnh hoặc quý tộc. |
| Bardic poetry | **Thi ca của các thi sĩ**; phân biệt với thơ ca nói chung. |
| Bardic caste | **Đẳng cấp thi sĩ**; chỉ một tầng lớp xã hội có vị thế và chức năng riêng. |
| Chronicle | **Biên niên sử**; cách dịch đã có trong glossary. |
| Bloodline | **Dòng dõi**; nhấn mạnh huyết thống và tính chính danh của gia tộc. |
| Brehon Law | **Luật Brehon**; giữ tên gọi lịch sử của hệ thống luật Ireland truyền thống. |
| Gallowglass | Giữ nguyên **Gallowglass**; tên gọi lịch sử của lực lượng chiến binh đánh thuê Ireland, không dịch thành một cấp bậc quân đội phổ thông. |
| Priestly class | **Giới giáo sĩ**; chỉ tầng lớp xã hội, không phải một chức danh riêng lẻ. |
| Genealogy | **Phả hệ**; trong câu số nhiều có thể diễn đạt tự nhiên là việc ghi chép phả hệ. |
| Gone Native | **Hòa nhập với người bản địa**; chỉ sự biến đổi tập quán và bản sắc sau nhiều thế hệ chung sống. |
| Officiate (ceremonies) | **Chủ trì**; dùng cho việc cử hành/chủ trì lễ đăng quang, hôn lễ và nghi lễ. |
| Outmoded | **Lỗi thời**; chỉ tập tục hoặc quan niệm đã không còn phù hợp với thời đại. |



## 57. Quyết định thuật ngữ – Dauphiné flavor (đã Approved)

Phạm vi: `source/events/DHE/flavor_fra_dau_l_english.yml`. Các thuật ngữ được duyệt theo ngữ cảnh việc chuyển nhượng Dauphiné (Viennois), quyền tự trị và địa vị của tước hiệu Dauphin:

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Delphinal Statute | **Quy chế Dauphiné**; tên gọi văn kiện/quy chế gắn với Dauphiné. |
| Dauphin title | **Tước hiệu Dauphin**; giữ nguyên danh xưng lịch sử Pháp, không dịch thành "Thái tử" trong ngữ cảnh này. |
| Sale (territorial transaction) | **Việc chuyển nhượng**; dùng theo mục đã có trong glossary khi nói đến việc chuyển giao lãnh thổ theo thỏa thuận. |
| Lands and titles | **Lãnh thổ và tước hiệu** khi chỉ các quyền cai trị và địa vị được chuyển nhượng cùng nhau. |
| Exempted from taxation | **Được miễn thuế** khi chỉ điều kiện miễn nghĩa vụ thuế đối với lãnh thổ. |
| Decrees (state) | **Sắc lệnh** khi chỉ các mệnh lệnh/quy định do Nhà nước ban hành. |
| Bail out (financial) | **Cứu nguy về tài chính** khi chỉ việc giải quyết khó khăn tài chính hoặc gánh nợ cho một chủ thể; không dịch sát thành "bảo lãnh". |
| Familial debt | **Nợ của gia tộc** khi chỉ khoản nợ do gia tộc để lại/thừa kế. |
| Forfeit titles and rule | **Từ bỏ tước hiệu và quyền cai trị** khi chủ thể phải từ bỏ cả địa vị lẫn quyền cai trị lãnh địa. |
| Junior partner (Personal union) | **Đối tác cấp dưới** khi chỉ vị thế của một quốc gia trong liên minh cá nhân. |
| Personal union | **Liên minh cá nhân** khi hai quốc gia có chung quân chủ nhưng vẫn giữ tư cách chính trị riêng. |
| Bestowed to the heir | **Trao cho người kế vị** khi tước hiệu được ban/truyền cho người kế vị. |

Ghi chú: **Autonomy** tiếp tục dùng **Quyền tự trị** theo glossary hiện hành; trong câu mô tả kết quả thỏa thuận có thể diễn đạt tự nhiên là **duy trì quyền tự trị**.

## 9. Quyết định thuật ngữ – Hansa flavor (đã Approved)

Phạm vi: `source/events/DHE/flavor_hsa_l_english.yml`. Các thuật ngữ dưới đây được phê duyệt cho ngữ cảnh lịch sử và thiết chế của Hansa:

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Hansa | **Hansa** – tên riêng của liên minh/thực thể thương mại; giữ nguyên. |
| Hanseatic League | **Liên minh Hanse** – tên gọi đầy đủ của liên minh các thành thị thương mại. |
| Tagfahrt | **Hội nghị Hansa** – cuộc hội nghị trung tâm có sự tham dự của các thành viên liên minh. |
| Ratssendeboten | **Sứ giả hội đồng thành thị** – đại diện do các cộng đồng thành viên cử đến hội nghị để trình bày lập trường và đồng thuận địa phương. Giữ nguyên dạng gốc khi được dùng như danh xưng trong ngoặc nghiêng ở source. |
| Einung | **Nguyên tắc đồng thuận** – truyền thống Hạ Saxon về việc hình thành đồng thuận trong nghị bàn; không dịch thành một cơ quan hay hội nghị. |
| Syndic | **Quan chức pháp chế** – viên chức thường trực được đào tạo luật pháp, phụ trách bảo vệ và mở rộng các thỏa thuận ngoại giao của những thành thị thành viên. Giữ nguyên tên chức danh gốc khi cần nhận diện thiết chế lịch sử. |
| Staple | **Trung tâm trung chuyển hàng hóa** – đầu mối thương mại được thiết lập tại điểm cuối hoặc trên tuyến buôn bán; không dịch theo nghĩa ghim/kẹp hay vật dụng. |

## 10. Quyết định thuật ngữ – Venice–Ottoman conflict (Approved)

Phạm vi: `source/events/DHE/flavor_ven_tur_conflict_l_english.yml`. Các cách dịch sau được duyệt cho ngữ cảnh xung đột thương mại và lãnh thổ giữa Venice với Ottoman:

| Thuật ngữ | Cách dịch đã duyệt | Quy tắc ngữ cảnh |
|---|---|---|
| Trade port | **Cảng thương mại** | Cảng có vai trò trong mạng lưới thương mại; dùng nhất quán với nội dung yêu cầu nhượng cảng để bù đắp tổn thất. |
| Commercial empire | **Đế chế thương mại** | Hệ thống các vị thế, cơ sở và lợi ích thương mại của Venice; không hàm ý nhất thiết là một đế quốc chính trị. |
| Trade lanes | **Tuyến thương mại** | Các tuyến giao thương, trong ngữ cảnh này chủ yếu là tuyến hàng hải. |
| Morean Confrontation | **Đối đầu tại Morea** | Tên modifier gắn với yêu sách và tình trạng đối đầu quanh bán đảo Morea; không mở rộng nghĩa thành một cuộc chiến đã diễn ra. |

## 55. Quyết định thuật ngữ – Hungary–Serbia flavor (đã Approved)

Phạm vi: `source/events/DHE/flavor_hun_ser_l_english.yml`. Các thuật ngữ được duyệt theo ngữ cảnh đề nghị trao đổi và hoàn trả lãnh thổ giữa Hungary và Serbia:

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Transfer control | **Chuyển giao quyền kiểm soát** khi chỉ việc chuyển quyền kiểm soát một địa điểm giữa các quốc gia; phân biệt với **Transfer ownership – Chuyển giao quyền sở hữu**, nhấn mạnh quyền sở hữu. |
| Return (territory) | **Hoàn trả** khi nói về việc trao lại lãnh thổ hoặc địa điểm từng thuộc về một quốc gia. |

## 59. Quyết định thuật ngữ – Lusatian Pledge (đã Approved)

Phạm vi: `source/events/DHE/flavor_sale_of_lusatia_l_english.yml`. Các thuật ngữ được duyệt theo ngữ cảnh việc cầm cố quyền lợi tại Lusatia trong thời hạn, gia hạn thỏa thuận, rồi cân nhắc chuyển nhượng hoàn toàn lãnh thổ và tước hiệu:

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Pledge (territorial) | **Sự cầm cố** khi quyền lợi/nguồn thu từ lãnh thổ được giao cho bên khác trong một thời hạn; không đồng nghĩa với chuyển nhượng quyền cai trị hoàn toàn. |
| Lusatian Pledge | **Việc cầm cố Lusatia** khi chỉ thỏa thuận lịch sử cụ thể. |
| Renew the Pledge | **Gia hạn việc cầm cố** khi kéo dài hiệu lực của thỏa thuận. |
| Inheritance | **Thừa kế** khi lãnh thổ được tiếp nhận do quyền thừa kế. |
| Nominal ruler | **Người cai trị trên danh nghĩa** khi chủ thể vẫn giữ địa vị cai trị chính thức nhưng quyền hưởng lợi tức đã được giao cho bên nhận cầm cố. |
| Sell the title and lands | **Bán tước hiệu và lãnh thổ** khi chuyển nhượng toàn bộ quyền và đất đai, khác với cầm cố có thời hạn. |
| Return into our fold | **Trở về quyền cai trị của ta** khi lãnh thổ hết thời hạn cầm cố và quay lại quyền cai trị của chủ thể ban đầu. |
| Vassal fees | **Khoản phí chư hầu** khi chỉ khoản đóng góp định kỳ của nước phụ thuộc. |

Ghi chú: **Margraviate** tiếp tục dùng **Phiên hầu quốc** theo glossary hiện hành; **Financial backing** dùng **Nguồn hỗ trợ tài chính** trong văn cảnh này.

## 60. Quyết định thuật ngữ – England flavor (Navy Board, đã Approved)

Phạm vi: `source/events/DHE/flavor_eng_l_english.yml`, sự kiện 8. Phân biệt ba thiết chế trong cùng ngữ cảnh lịch sử:

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Board of Admiralty | **Hội đồng Hải quân**; cơ quan lãnh đạo chiến lược và giám sát hạm đội. |
| Admiralty | **Bộ Hải quân**; cách gọi ngắn của Board of Admiralty trong văn cảnh này. |
| Navy Board | **Nha Hải quân**; cơ quan phụ trách sản xuất và sửa chữa chiến hạm, phân biệt với Board of Admiralty. |
