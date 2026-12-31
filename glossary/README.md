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

## 60. Quyết định thuật ngữ – Maghrebi Wars (đã Approved)

Phạm vi: `source/events/DHE/flavor_mor_maghrebi_wars_l_english.yml`. Các thuật ngữ được phê duyệt trong ngữ cảnh khủng hoảng kế vị Hafsid tại Tunis và sự can thiệp của triều đại Marinid.

| Thuật ngữ | Cách dịch đã duyệt / quy tắc phân biệt |
|---|---|
| Coup | **Đảo chính**; hành động lật đổ người cai trị và đoạt quyền lực. |
| Usurper | **Kẻ tiếm quyền**; người chiếm đoạt ngai vị hoặc quyền cai trị trái chính thống. Phân biệt với *Pretender* → **Kẻ tiếm vị** đã có trong glossary. |
| Loyalist (succession crisis) | **Phe trung thành**; phe ủng hộ người kế vị hợp pháp trong khủng hoảng kế vị, không mặc định mang nghĩa bảo vệ chế độ quân chủ nói chung. |
| Legitimate ruler | **Người cai trị chính thống**; người có quyền cai trị hợp pháp theo trật tự kế vị. |
| Succession | **Kế vị**; việc chuyển giao ngai vị hoặc quyền cai trị. |
| Assassination | **Ám sát**; hành động bí mật sát hại một nhân vật, thường vì mục đích chính trị. |
| Annexation | **Sáp nhập**; đưa lãnh thổ hoặc quốc gia khác vào quyền cai trị của mình. |
| Guarantor | **Bên bảo đảm**; chủ thể đứng ra bảo đảm việc kế vị của một triều đại hoặc quốc gia khác. |
| Capture (person) | **Bắt giữ**; bắt được một người, phân biệt với chiếm giữ lãnh thổ hoặc địa điểm. |
| Peer (political entity) | **Quốc gia đồng cấp**; quốc gia có địa vị tương đương trong quan hệ chính trị/ngoại giao. |
| Dynasty (ruling house) | **Triều đại** khi chỉ một vương triều hoặc thời kỳ cai trị; phân biệt với *Dynasty* → **Dòng tộc** khi nhấn mạnh huyết thống/gia tộc. |
| Execute (person) | **Hành quyết**; thi hành án tử hình đối với một người. |
