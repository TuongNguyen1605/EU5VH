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


## 26. Quyết định thuật ngữ – England flavor, events 66–73 (đã Approved)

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

## 27. Quyết định thuật ngữ – England flavor, events 74–83 (đã Approved)

Phạm vi: `source/events/DHE/flavor_eng_l_english.yml`. Các thuật ngữ thuộc lịch sử quân sự và khí hậu, xung đột giữa giới học đường với cư dân đô thị, âm mưu chính trị thời Trung đại, lễ Hiển Linh và sự phát triển của quần vợt.

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Black Monday | **Ngày thứ Hai Đen tối**, tên gọi trận bão mưa đá dữ dội gây tổn thất cho quân đội Anh năm 1360; không liên quan đến khủng hoảng tài chính hiện đại. |
| St Scholastica Day Riot | **Bạo loạn ngày lễ Thánh Scholastica**, cuộc xung đột lịch sử giữa sinh viên Đại học Oxford và cư dân thị trấn. |
| Emissary | **Sứ giả**, người được cử đi truyền đạt tin tức hoặc thực hiện nhiệm vụ; không mặc định là đại sứ có tư cách ngoại giao chính thức. |
| Establishment (political) | **Giới cầm quyền / thiết chế hiện hữu** khi chỉ cơ cấu quyền lực đang nắm ưu thế; trong event 76, dùng **giới cầm quyền trước đây**. |
| The Whispers of the Halls | **Lời thì thầm trong cung điện**, tiêu đề sự kiện về tin đồn âm mưu trong triều đình. |
| The Covert Insurrection | **Cuộc nổi dậy bí mật**, chỉ âm mưu nổi dậy được chuẩn bị kín đáo. |
| Feast of Epiphany | **Lễ Hiển Linh**, ngày lễ Kitô giáo kỷ niệm việc Ba đạo sĩ đến thăm Chúa Hài Đồng. |
| Magi | **Ba đạo sĩ**, chỉ các nhà thông thái trong câu chuyện Giáng Sinh; không dịch thành **pháp sư**. |
| Epiphany Rising | **Khởi nghĩa Hiển Linh**, tên gọi cuộc nổi dậy lịch sử gắn với dịp Lễ Hiển Linh. |
| Coup d'État | **Đảo chính**, hành động dùng lực lượng để bắt giữ hoặc lật đổ người đứng đầu chính quyền. |
| Men-at-arms | **Binh sĩ vũ trang**, chiến binh thời Trung đại được trang bị vũ khí và giáp trụ; không mặc định là lính đánh thuê. |
| Little Ice Age | **Tiểu Băng hà**, giai đoạn khí hậu lạnh kéo dài trong lịch sử. |
| Chalk the door | **Viết dấu phấn lên cửa**, phong tục dịp Lễ Hiển Linh, thường ghi ký hiệu và năm bằng phấn để cầu phúc cho gia đình. |

## 28. Quyết định thuật ngữ – England flavor, events 84–90 (đã Approved)

Phạm vi: `source/events/DHE/flavor_eng_l_english.yml`. Các thuật ngữ thuộc lịch sử tiền tệ, hoạt động hành hương và bác ái Kitô giáo, biên niên sử Trung đại, thủ tục pháp lý và phong trào nổi dậy xứ Wales.

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Florin (currency) | **Đồng florin**, chỉ đồng tiền florin được sử dụng trong thương mại châu Âu; không dịch thành tên đơn vị tiền tệ hiện đại tương đương. |
| Gold Florin | **Đồng florin vàng**, tên loại tiền vàng được đúc tại Anh dưới triều Edward III. |
| Hospice | **Nhà lưu trú hành hương** khi chỉ cơ sở lịch sử đón tiếp và chăm sóc khách hành hương; tránh cách hiểu là bệnh viện hiện đại. |
| Plenary indulgence | **Ân xá toàn phần**, phân biệt với **Ân xá** dùng cho *Indulgence* nói chung. |
| Rosary | **Tràng hạt Mân Côi**, vật dụng cầu nguyện trong truyền thống Công giáo. |
| Universal history | **Lịch sử thế giới**, chỉ lối biên soạn lịch sử bao quát toàn thể thế giới đã biết. |
| Benedictine monk | **Tu sĩ dòng Biển Đức**, thành viên dòng tu theo tu luật Thánh Biển Đức. |
| Chronicler | **Nhà chép sử**, người biên soạn hoặc ghi chép các sự kiện theo lối biên niên. |
| Glyndŵr Rising | **Khởi nghĩa Glyndŵr**, tên gọi cuộc nổi dậy do Owain Glyndŵr lãnh đạo tại Wales đầu thế kỷ XV. |
| Levy troops | **Trưng tập quân**, chỉ việc huy động người vào phục vụ quân sự. |
| Appeal to the law courts | **Đệ đơn lên tòa án**, chỉ việc đưa vụ việc đến cơ quan xét xử; phân biệt với *Appeal (medieval legal procedure)* → **Thủ tục truy tố**. |
| The Polychronicon | Giữ nguyên tên tác phẩm, in nghiêng; không Việt hóa nhan đề riêng. |

