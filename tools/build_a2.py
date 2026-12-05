"""Tạo 5 video A2 (kênh Listening Time) từ transcript YouTube đã làm sạch."""
import json, os
OUT = os.path.join(os.path.dirname(__file__), '..', 'data', 'videos')
INTRO = "Hey everybody, welcome to this A2 English listening practice video. You can use this video to practice your listening and comprehension as I speak."
INTRO_VI = "Chào mọi người, chào mừng đến với video luyện nghe tiếng Anh A2. Bạn có thể dùng video này để luyện nghe và hiểu khi tôi nói."
SUB = " Before we start, remember to subscribe to the channel, click on the bell and follow us on Instagram. You ready?"
SUB_VI = " Trước khi bắt đầu, nhớ đăng ký kênh, bấm chuông và theo dõi trên Instagram nhé. Sẵn sàng chưa?"

def Q(type_, q, opts, ans, explain, clue):
    return {"type": type_, "q": q, "options": opts, "answer": ans, "explain": explain, "clue": clue}

def L(t, en, vi):
    return {"t": t, "en": en, "vi": vi}

videos = []

# ---------------- 1. Travel ----------------
videos.append({
 "id": "a2-travel", "youtubeId": "gOMypAhVaXE", "title": "A2 English Listening Practice — Travel", "duration": "3:32",
 "summary": {
  "oneLine": "Hawaii, road trip ở Ý, ba lô qua Tây Ban Nha bị rệp cắn, và chuyến bay — mặt tốt và xấu của du lịch.",
  "overview": "Người nói kể về sở thích du lịch: từng đến Hawaii 6–7 lần nhưng thích vùng quê, rừng núi hơn biển; vừa lái xe qua vùng Tuscany (Ý). Chuyến đi ba lô ở Bồ Đào Nha và Tây Ban Nha thì vất vả, ở nhà nghỉ rẻ và bị rệp cắn ở Madrid, nên anh khuyên đọc đánh giá trước khi đặt phòng. Giờ anh hay ở Airbnb. Phần tệ nhất của du lịch là chuyến bay: trễ, hủy, hai lần phải ngủ ở sân bay.",
  "points": [
   {"text": "Đến Hawaii 6–7 lần, nhưng thích vùng quê, rừng, núi hơn biển. Vừa road trip qua Tuscany (Ý).", "seg": 1},
   {"text": "Đi ba lô ở Bồ Đào Nha và Tây Ban Nha: nhà nghỉ chất lượng thấp, bị rệp cắn ở Madrid. Lời khuyên: đọc đánh giá trước.", "seg": 2},
   {"text": "Giờ thích Airbnb. Chuyến bay là phần tệ nhất: trễ, hủy, hai lần ngủ lại sân bay.", "seg": 3}
  ],
  "vocab": [
   {"en": "countryside", "vi": "vùng quê"}, {"en": "road trip", "vi": "chuyến đi bằng ô tô đường dài"},
   {"en": "backpacking", "vi": "du lịch ba lô"}, {"en": "hostel", "vi": "nhà nghỉ giá rẻ, ở chung"},
   {"en": "bedbugs", "vi": "rệp giường"}, {"en": "sensitive skin", "vi": "da nhạy cảm"},
   {"en": "delay / canceled", "vi": "bị trễ / bị hủy"}, {"en": "once in a while", "vi": "thỉnh thoảng"}
  ]
 },
 "segments": [
  {"title": "Hawaii và chuyến road trip qua Tuscany", "start": 0, "end": 87.5,
   "summary": "Anh rất thích du lịch, từng đến Hawaii 6–7 lần, nơi có biển đẹp và nhịp sống chậm. Nhưng nói chung anh thích vùng quê, rừng, núi hơn biển, nên hay cắm trại và đi road trip. Gần đây anh lái xe qua vùng Tuscany ở Ý và rất khuyên mọi người thử.",
   "lines": [
    L(0.0, INTRO + " You ready?", INTRO_VI + " Sẵn sàng chưa?"),
    L(11.0, "So today I'm going to talk about travel. Traveling is one of the funnest activities. I've always loved traveling.", "Hôm nay tôi sẽ nói về du lịch. Du lịch là một trong những hoạt động vui nhất. Tôi luôn thích đi du lịch."),
    L(19.5, "When I was young, my family and I traveled to Hawaii many times.", "Hồi nhỏ, gia đình tôi đã đi Hawaii nhiều lần."),
    L(24.5, "In case you don't know much about Hawaii, it's an island in the middle of the Pacific Ocean, and it's also one of the 50 states of the US.", "Nếu bạn chưa biết nhiều về Hawaii: đó là một hòn đảo giữa Thái Bình Dương, và cũng là một trong 50 bang của Mỹ."),
    L(33.5, "I've been there about six or seven times — I don't remember how many exactly. It's definitely one of my favorite places in the world.", "Tôi đã đến đó khoảng sáu, bảy lần, không nhớ chính xác. Đó chắc chắn là một trong những nơi tôi thích nhất thế giới."),
    L(42.5, "Hawaii has plenty of really beautiful beaches, and the lifestyle there is slow and calm.", "Hawaii có rất nhiều bãi biển đẹp, và nhịp sống ở đó chậm rãi, yên bình."),
    L(49.5, "But even though Hawaii is one of my favorite places to travel to, in general I prefer the countryside, the forests or the mountains more than the beach.", "Nhưng dù Hawaii là nơi tôi rất thích, nói chung tôi thích vùng quê, rừng hay núi hơn là biển."),
    L(60.5, "So I love taking camping trips and road trips. I've taken a few different road trips through the US before, and I just recently took a road trip through the Tuscany region of Italy.", "Vì vậy tôi thích đi cắm trại và đi road trip. Tôi đã có vài chuyến road trip khắp nước Mỹ, và gần đây vừa lái xe qua vùng Tuscany của Ý."),
    L(73.0, "It was one of the most incredible experiences I've ever had. If you ever get the chance to go to Italy, I highly recommend you rent a car and drive through Tuscany. Trust me, you won't be disappointed.", "Đó là một trong những trải nghiệm tuyệt vời nhất của tôi. Nếu có dịp đến Ý, tôi rất khuyên bạn thuê xe và lái qua Tuscany. Tin tôi đi, bạn sẽ không thất vọng.")
   ],
   "questions": [
    Q("Chi tiết", "How many times has he been to Hawaii?", ["About two or three times", "About six or seven times", "More than ten times", "Never"], 1, "\"I've been there about six or seven times. I don't remember how many exactly.\"", [4]),
    Q("Chi tiết", "In general, what kind of places does he prefer?", ["Beaches", "The countryside, forests or mountains", "Big cities", "Small islands"], 1, "\"In general I prefer the countryside, the forests or the mountains more than the beach.\" Dù rất thích Hawaii, anh vẫn thích núi rừng hơn biển.", [6]),
    Q("Chi tiết", "Where did he recently take a road trip?", ["Through Hawaii", "Through the Tuscany region of Italy", "Through Portugal", "Through California"], 1, "\"I just recently took a road trip through the Tuscany region of Italy.\"", [7]),
    Q("Từ trong ngữ cảnh", "\"Trust me, you won't be disappointed\" means…", ["You will probably not like it.", "You will definitely enjoy it.", "You should not trust me.", "It is very expensive."], 1, "\"Won't be disappointed\" = sẽ không thất vọng, tức là chắc chắn sẽ thích.", [8])
   ]},
  {"title": "Đi ba lô ở Bồ Đào Nha và Tây Ban Nha", "start": 87.5, "end": 148.0,
   "summary": "Lần đầu đi du lịch ba lô qua Bồ Đào Nha và Tây Ban Nha rất vất vả: đi bộ, đi xe buýt, tàu, lúc nào cũng đeo ba lô nặng. Họ ở nhà nghỉ chất lượng thấp; tệ nhất là anh bị rệp cắn ở Madrid, và vì da nhạy cảm nên nổi mụn sưng khắp tay. Lời khuyên: đọc đánh giá trên mạng trước, đôi khi nên trả thêm tiền để ở chỗ tốt hơn.",
   "lines": [
    L(87.5, "Speaking of Europe, I also took a backpacking trip through Portugal and Spain a few years ago.", "Nhân nói về châu Âu, vài năm trước tôi cũng đi du lịch ba lô qua Bồ Đào Nha và Tây Ban Nha."),
    L(95.0, "It was my first time backpacking, and it wasn't easy. We spent a lot of time walking and taking buses and trains, and the whole time we had these big backpacks on our backs.", "Đó là lần đầu tôi đi ba lô và không hề dễ. Chúng tôi đi bộ, đi xe buýt, tàu hỏa rất nhiều, và lúc nào cũng đeo những chiếc ba lô to trên lưng."),
    L(106.0, "We stayed in some pretty low-quality hostels, and thus we had some bad experiences.", "Chúng tôi ở mấy nhà nghỉ khá kém chất lượng, nên gặp vài trải nghiệm tồi tệ."),
    L(112.0, "The worst thing that happened to me was that I was bitten by bedbugs when I was in Madrid.", "Điều tệ nhất là tôi bị rệp giường cắn khi ở Madrid."),
    L(118.0, "I don't know if you've ever been bitten by bedbugs before, but it's not a fun experience. And for me it was worse, because I have really sensitive skin.", "Không biết bạn đã bị rệp cắn bao giờ chưa, nhưng chẳng vui chút nào. Với tôi còn tệ hơn vì da tôi rất nhạy cảm."),
    L(127.0, "So I didn't just have little red spots on my skin — I had big, swollen sores all over my arms.", "Nên tôi không chỉ có mấy chấm đỏ nhỏ, mà là những vết sưng to khắp cánh tay."),
    L(134.0, "So if you plan on staying in hostels when you travel, you should definitely read the online reviews first.", "Vì vậy nếu bạn định ở nhà nghỉ khi đi du lịch, nhất định phải đọc đánh giá trên mạng trước."),
    L(141.0, "Sometimes it's better to pay a little more money to stay in a better place.", "Đôi khi trả thêm chút tiền để ở chỗ tốt hơn lại đáng hơn.")
   ],
   "questions": [
    Q("Chi tiết", "Which countries did he go backpacking through?", ["Italy and France", "Portugal and Spain", "The US and Mexico", "Spain and Italy"], 1, "\"I also took a backpacking trip through Portugal and Spain a few years ago.\" Ý (Italy) là chuyến road trip ở đoạn 1.", [0]),
    Q("Chi tiết", "What was the worst thing that happened to him?", ["He lost his backpack.", "He was bitten by bedbugs in Madrid.", "He missed his train.", "He got sick from the food."], 1, "\"The worst thing that happened to me was that I was bitten by bedbugs when I was in Madrid.\"", [3]),
    Q("Suy luận", "Why was the bedbug experience worse for him?", ["He was allergic to the hostel food.", "He has really sensitive skin.", "He had no money for a doctor.", "He was traveling alone."], 1, "\"For me it was worse, because I have really sensitive skin.\" Nên anh bị sưng to khắp tay.", [4, 5]),
    Q("Ý chính", "What is his advice about hostels?", ["Never stay in hostels.", "Read the online reviews first; paying a little more can be better.", "Always choose the cheapest one.", "Bring your own bed."], 1, "\"You should definitely read the online reviews first. Sometimes it's better to pay a little more money to stay in a better place.\"", [6, 7])
   ]},
  {"title": "Airbnb, chuyến bay và tổng kết", "start": 148.0, "end": 212.0,
   "summary": "Có người chỉ thích khách sạn, có người thích Airbnb; dạo này anh luôn ở Airbnb vì tốt hơn nhà nghỉ. Chuyến bay là phần tệ nhất của du lịch: anh chưa gặp chuyến bay quá tệ, nhưng từng bị trễ lâu, bị hủy chuyến, và hai lần phải ngủ qua đêm ở sân bay. Du lịch có cả mặt tốt và xấu, nhưng thỉnh thoảng đi đâu đó vẫn rất tuyệt.",
   "lines": [
    L(148.0, "Some people only like staying in hotels, and other people really like Airbnbs.", "Có người chỉ thích ở khách sạn, có người lại rất thích Airbnb."),
    L(153.5, "And lately I've been staying at Airbnbs no matter where I travel. It's definitely better than staying in hostels, in my opinion.", "Dạo này đi đâu tôi cũng ở Airbnb. Theo tôi, chắc chắn tốt hơn ở nhà nghỉ."),
    L(163.0, "Another aspect of travel that's really important is the flight. This is probably the worst part about traveling — actually, it is the worst part, definitely.", "Một khía cạnh quan trọng khác là chuyến bay. Đây có lẽ là phần tệ nhất của du lịch, mà không, chắc chắn là tệ nhất." ),
    L(174.0, "I've been pretty lucky, because I haven't had any really bad flights, but I have had experiences with long delays and canceled flights, which can really ruin your trip.", "Tôi khá may mắn vì chưa gặp chuyến bay nào thật tệ, nhưng từng bị trễ rất lâu và bị hủy chuyến, điều có thể phá hỏng cả chuyến đi."),
    L(185.0, "There were two times when I had to spend the night at the airport, which was terrible. I hope you guys don't ever have that experience.", "Có hai lần tôi phải qua đêm ở sân bay, thật kinh khủng. Mong các bạn không bao giờ phải trải qua."),
    L(193.5, "So overall, there are good and bad things about traveling, but I think we can all agree that it's nice to travel once in a while.", "Nói chung, du lịch có cả mặt tốt và xấu, nhưng ai cũng đồng ý rằng thỉnh thoảng đi du lịch thật tuyệt."),
    L(202.0, "Okay, that's all for today. Leave a comment and tell me your favorite place that you've traveled to. I'll see you next video.", "Hôm nay vậy thôi. Hãy bình luận cho tôi biết nơi bạn thích nhất từng đến. Hẹn gặp ở video sau.")
   ],
   "questions": [
    Q("Chi tiết", "Where does he usually stay when he travels these days?", ["In hotels", "In Airbnbs", "In hostels", "In a tent"], 1, "\"Lately I've been staying at Airbnbs no matter where I travel.\"", [1]),
    Q("Chi tiết", "What does he say is the worst part about traveling?", ["Packing", "The flight", "The food", "Spending money"], 1, "\"Another aspect of travel… is the flight. This is probably the worst part about traveling.\"", [2]),
    Q("Chi tiết", "How many times did he have to spend the night at the airport?", ["Once", "Twice", "Three times", "Never"], 1, "\"There were two times when I had to spend the night at the airport.\"", [4]),
    Q("Từ trong ngữ cảnh", "\"It's nice to travel once in a while\" — \"once in a while\" means…", ["every day", "sometimes, not very often", "only once in your life", "for a long time"], 1, "\"Once in a while\" = thỉnh thoảng.", [5])
   ]}
 ]})

# ---------------- 2. Clothes and Fashion ----------------
videos.append({
 "id": "a2-clothes-fashion", "youtubeId": "audbOVSuCds", "title": "A2 English Listening Practice — Clothes and Fashion", "duration": "3:44",
 "summary": {
  "oneLine": "Phong cách ăn mặc thay đổi theo tuổi: quần áo rộng thùng thình, giày bóng rổ, rồi chỉ cần thoải mái; và các cửa hàng, trung tâm thương mại ở Mỹ.",
  "overview": "Người nói không mấy hứng thú với thời trang. Anh kể phong cách thay đổi qua các thời kỳ: cấp 2 mặc đồ rộng thùng thình, cấp 3 mê giày bóng rổ và phối màu giày với áo, lên đại học thì thôi quan tâm, giờ chỉ mặc cho thoải mái. Năm 17 tuổi anh làm việc đầu tiên ở cửa hàng Hollister. Ngày nay anh mua ở H&M hoặc cửa hàng bách hóa; ở Mỹ, cửa hàng quần áo phổ biến thường nằm trong trung tâm thương mại (mall).",
  "points": [
   {"text": "Cấp 2 bắt đầu để ý quần áo; giai đoạn mặc đồ rộng thùng thình, không đẹp.", "seg": 1},
   {"text": "Cấp 3 mê giày bóng rổ, phối màu giày với áo; đại học thôi quan tâm; giờ là người kém sành điệu nhất. Việc đầu tiên năm 17 tuổi ở Hollister.", "seg": 2},
   {"text": "Giờ mua ở H&M hoặc cửa hàng bách hóa. Ở Mỹ, cửa hàng quần áo nằm trong mall; mùa Giáng sinh phải ở mall nhiều.", "seg": 3}
  ],
  "vocab": [
   {"en": "fashion sense", "vi": "gu thời trang"}, {"en": "baggy clothes", "vi": "quần áo rộng thùng thình"},
   {"en": "phase", "vi": "giai đoạn"}, {"en": "color-coordinated", "vi": "phối màu đồng bộ"},
   {"en": "casual", "vi": "thường ngày, thoải mái"}, {"en": "stylish", "vi": "sành điệu"},
   {"en": "department store", "vi": "cửa hàng bách hóa"}, {"en": "mall", "vi": "trung tâm thương mại"}
  ]
 },
 "segments": [
  {"title": "Gu thời trang thời cấp 2", "start": 0, "end": 79.0,
   "summary": "Anh không thích chủ đề thời trang lắm và nghĩ mình thuộc kiểu \"thiếu gu\". Cấp 2 là lúc anh bắt đầu để ý đến hãng, kiểu dáng, màu sắc quần áo. Giai đoạn đầu tiên là mặc đồ rộng thùng thình: áo quá dài, quần trễ xuống, nhìn lại ảnh cấp 2 chắc nhiều người phải hoảng.",
   "lines": [
    L(0.0, INTRO + " You ready?", INTRO_VI + " Sẵn sàng chưa?"),
    L(10.0, "So today I'm going to talk about clothes and fashion. This is a topic that I don't really like that much, but it's an important one.", "Hôm nay tôi sẽ nói về quần áo và thời trang. Đây là chủ đề tôi không thích lắm, nhưng nó quan trọng."),
    L(18.5, "Everybody wears clothes, and everybody has some kind of fashion — or lack of fashion. I might be one of those people that lacks fashion, but we'll get into that in a minute.", "Ai cũng mặc quần áo, và ai cũng có một kiểu thời trang nào đó, hoặc thiếu gu thời trang. Có lẽ tôi thuộc nhóm thiếu gu, nhưng lát nữa ta sẽ nói tới."),
    L(30.0, "First, let's talk about when we first develop our own fashion sense and take it seriously. For me, this was around the time when I was in middle school.", "Trước hết, hãy nói về lúc ta bắt đầu có gu thời trang riêng và nghiêm túc với nó. Với tôi, đó là khoảng thời cấp 2."),
    L(39.5, "Middle school is when I started paying attention to what kind of clothes I was wearing: what brands, what styles and what colors.", "Cấp 2 là lúc tôi bắt đầu để ý mình mặc gì: hãng nào, kiểu nào, màu gì."),
    L(48.0, "One of the first phases that I went through was the one where I wore really baggy clothes. Baggy clothes are clothes that are too big for you, and they come down lower than normal clothes.", "Một trong những giai đoạn đầu tiên là lúc tôi mặc đồ rất rộng. Quần áo rộng thùng thình là đồ quá cỡ, dài và trễ xuống thấp hơn bình thường."),
    L(59.5, "My shirts were too long, and my pants weren't pulled up high enough. It wasn't a good phase for me.", "Áo tôi quá dài, quần thì không kéo lên đủ cao. Đó không phải giai đoạn đẹp đẽ gì."),
    L(68.5, "I'm sure many of you can remember going through something like this when you were young. If we look back at our middle school pictures, some of us would be horrified.", "Chắc nhiều bạn cũng nhớ từng trải qua chuyện tương tự hồi nhỏ. Nhìn lại ảnh thời cấp 2, chắc vài người sẽ phải hoảng hồn.")
   ],
   "questions": [
    Q("Chi tiết", "How does he feel about the topic of clothes and fashion?", ["It's his favorite topic.", "He doesn't really like it that much, but it's important.", "He thinks it's not important.", "He has never thought about it."], 1, "\"This is a topic that I don't really like that much, but it's an important one.\"", [1]),
    Q("Chi tiết", "When did he start paying attention to his clothes?", ["In elementary school", "In middle school", "In college", "At his first job"], 1, "\"For me, this was around the time when I was in middle school.\"", [3, 4]),
    Q("Từ trong ngữ cảnh", "What are \"baggy clothes\"?", ["Clothes you carry in a bag", "Clothes that are too big and come down lower than normal", "Very expensive clothes", "Tight sports clothes"], 1, "\"Baggy clothes are clothes that are too big for you and they come down lower than normal clothes.\"", [5])
   ]},
  {"title": "Từ giày bóng rổ đến \"chỉ cần thoải mái\"", "start": 79.0, "end": 135.0,
   "summary": "Lên cấp 3, anh chơi bóng rổ nhiều nên mua đủ loại giày Air Jordan, Nike, còn phối màu giày với màu áo. Sau đó anh chuyển sang đồ thường ngày, và đến đại học thì thôi quan tâm. Giờ anh tự nhận là người kém sành điệu nhất, chỉ mặc đồ thoải mái và có ít quần áo. Việc làm đầu tiên năm 17 tuổi của anh là ở cửa hàng Hollister.",
   "lines": [
    L(79.0, "So once I got into high school, my style changed, because I started playing more basketball.", "Lên cấp 3, phong cách của tôi thay đổi vì tôi bắt đầu chơi bóng rổ nhiều hơn."),
    L(84.5, "Thus I started buying all kinds of Air Jordans, Nikes and other brands of basketball shoes.", "Vì thế tôi bắt đầu mua đủ loại giày Air Jordan, Nike và các hãng giày bóng rổ khác."),
    L(91.0, "I used to match the color of my shoes with the color of my shirts. I was super color-coordinated.", "Tôi từng phối màu giày với màu áo. Tôi phối màu cực kỳ đồng bộ."),
    L(97.5, "Then after that, I ditched the basketball phase and started wearing more casual clothes. And then finally, by the time I started college, I'd stopped caring so much about what clothes I wore.", "Sau đó tôi bỏ giai đoạn bóng rổ và mặc đồ thường ngày hơn. Rồi đến khi vào đại học, tôi không còn quan tâm nhiều tới việc mặc gì."),
    L(109.0, "Nowadays I'm the least stylish person you'll meet. I wear what's comfortable, and I don't have many clothes.", "Giờ tôi là người kém sành điệu nhất bạn từng gặp. Tôi mặc thứ gì thoải mái, và tôi không có nhiều quần áo."),
    L(117.0, "So now let's talk about some of the popular clothing stores that are out there.", "Giờ hãy nói về một số cửa hàng quần áo phổ biến."),
    L(121.0, "Back when I was 17, I got my first job at a clothing store called Hollister. Some of you might know this store. Actually, it was really popular back in my high school days, but I don't know how popular it is now.", "Năm 17 tuổi, tôi có công việc đầu tiên ở một cửa hàng quần áo tên Hollister. Có thể vài bạn biết cửa hàng này. Hồi tôi học cấp 3 nó rất nổi tiếng, nhưng không biết giờ còn nổi không.")
   ],
   "questions": [
    Q("Suy luận", "Why did his style change in high school?", ["He got a job at a store.", "He started playing more basketball.", "His parents bought his clothes.", "He moved to a new city."], 1, "\"My style changed because I started playing more basketball.\" Nên anh mua nhiều giày bóng rổ.", [0, 1]),
    Q("Từ trong ngữ cảnh", "\"I was super color-coordinated\" means he…", ["wore only black clothes", "matched the colors of his shoes and shirts", "didn't care about colors", "painted his shoes"], 1, "Câu ngay trước giải thích: \"I used to match the color of my shoes with the color of my shirts.\"", [2]),
    Q("Chi tiết", "How does he describe himself nowadays?", ["Very fashionable", "The least stylish person; he wears what's comfortable", "He buys new clothes every week", "He only wears basketball clothes"], 1, "\"Nowadays I'm the least stylish person you'll meet. I wear what's comfortable.\"", [4]),
    Q("Chi tiết", "Where did he get his first job at 17?", ["At Nike", "At a clothing store called Hollister", "At a mall restaurant", "At H&M"], 1, "\"Back when I was 17, I got my first job at a clothing store called Hollister.\" H&M là nơi anh mua đồ hiện nay.", [6])
   ]},
  {"title": "Cửa hàng quần áo và trung tâm thương mại ở Mỹ", "start": 135.0, "end": 212.0,
   "summary": "Giờ anh mua đồ ở H&M hoặc cửa hàng bách hóa như JCPenney, vì ở đó có rất nhiều lựa chọn. Anh kể vài chuỗi cửa hàng đồ thể thao và đồ nữ nổi tiếng ở Mỹ. Ở Mỹ, các cửa hàng phổ biến thường nằm trong trung tâm thương mại (mall), có cả trong nhà và ngoài trời. Anh không thích mall, nhưng mùa Giáng sinh phải đến đó nhiều để mua quà.",
   "lines": [
    L(135.0, "Now, when I go shopping, I either go to stores like H&M, or I go to department stores like JCPenney.", "Bây giờ khi đi mua sắm, tôi hoặc đến cửa hàng như H&M, hoặc đến cửa hàng bách hóa như JCPenney."),
    L(141.5, "Department stores are really big stores that sell all kinds of clothes, jewelry, electronics and other things from many different brands.", "Cửa hàng bách hóa là những cửa hàng rất lớn, bán đủ loại quần áo, trang sức, đồ điện tử và nhiều thứ khác của nhiều hãng."),
    L(150.5, "I like these stores because they have a huge selection of clothes.", "Tôi thích những cửa hàng này vì có rất nhiều lựa chọn quần áo."),
    L(155.0, "Some of the most popular athletic clothing stores in the US include Nike, Foot Locker and Dick's Sporting Goods. For women, Forever 21, Zara and Abercrombie & Fitch are some of the popular stores. Do you have these stores in your country?", "Một số cửa hàng đồ thể thao nổi tiếng nhất ở Mỹ là Nike, Foot Locker và Dick's Sporting Goods. Với phụ nữ, Forever 21, Zara và Abercrombie & Fitch là những cửa hàng phổ biến. Nước bạn có những cửa hàng này không?"),
    L(171.5, "In the US, most popular clothing stores are found in shopping malls — here we just call them malls.", "Ở Mỹ, phần lớn cửa hàng quần áo nổi tiếng nằm trong trung tâm thương mại, ở đây chúng tôi gọi tắt là \"mall\"."),
    L(178.5, "You can find malls everywhere in the US. I think most of them are indoor malls, but there are plenty of outdoor malls too.", "Ở Mỹ đâu cũng có mall. Tôi nghĩ phần lớn là mall trong nhà, nhưng cũng có nhiều mall ngoài trời."),
    L(186.0, "I'm not a big fan of malls, but there are definitely times when I need to go there to buy something. And during the Christmas season, I have to spend much more time at the mall, buying presents for everyone.", "Tôi không thích mall lắm, nhưng có lúc vẫn phải đến mua đồ. Và mùa Giáng sinh, tôi phải ở mall lâu hơn nhiều để mua quà cho mọi người."),
    L(197.5, "Okay, that's all for today. Leave a comment and tell me what your favorite clothing store is. I'll see you next time.", "Hôm nay vậy thôi. Hãy bình luận cho tôi biết cửa hàng quần áo bạn thích nhất. Hẹn gặp lại.")
   ],
   "questions": [
    Q("Từ trong ngữ cảnh", "What is a \"department store\"?", ["A small shop that sells only shoes", "A really big store that sells many kinds of things from many brands", "An online store", "A store for office supplies"], 1, "\"Department stores are really big stores that sell all kinds of clothes, jewelry, electronics and other things from many different brands.\"", [1]),
    Q("Chi tiết", "Why does he like department stores?", ["They are cheap.", "They have a huge selection of clothes.", "They are close to his house.", "They are never crowded."], 1, "\"I like these stores because they have a huge selection of clothes.\"", [2]),
    Q("Chi tiết", "In the US, where are most popular clothing stores found?", ["On the internet", "In shopping malls", "In small streets downtown", "At airports"], 1, "\"In the US, most popular clothing stores are found in shopping malls.\"", [4]),
    Q("Chi tiết", "When does he have to spend much more time at the mall?", ["In summer", "During the Christmas season", "On his birthday", "Every weekend"], 1, "\"During the Christmas season, I have to spend much more time at the mall buying presents for everyone.\" Thường ngày anh không thích mall.", [6])
   ]}
 ]})

# ---------------- 3. Zoo Animals ----------------
videos.append({
 "id": "a2-zoo-animals", "youtubeId": "2Yk1M6URsCU", "title": "A2 English Listening Practice — Zoo Animals", "duration": "3:42",
 "summary": {
  "oneLine": "Một vòng quanh sở thú San Diego: gấu trúc, gấu chó, thú châu Phi, khỉ, khỉ đột, gấu Bắc Cực và chim cánh cụt.",
  "overview": "Người nói đến từ San Diego, nơi có một trong những sở thú tốt nhất thế giới. Anh đi qua các khu: gấu trúc (ai cũng mê, nhưng anh thấy chán), gấu chó (con vật anh từng nghiên cứu ở đại học), khu thú châu Phi (sư tử thì toàn nằm ngủ, voi thì năng động), khỉ và khỉ đột, khu Bắc Cực với gấu trắng và chim cánh cụt, loài anh rất thích.",
  "points": [
   {"text": "Sở thú San Diego nổi tiếng; gấu trúc được yêu thích vì dễ thương và hiếm sở thú có, nhưng anh thấy chúng chán.", "seg": 1},
   {"text": "Anh thích gấu chó (nhỏ, hay leo cây). Khu thú châu Phi đông khách; sư tử lười, voi năng động.", "seg": 2},
   {"text": "Khỉ nhỏ hiếu động, khỉ đột trầm hơn nhưng nhìn sát kính rất đáng sợ. Khu Bắc Cực có gấu trắng và chim cánh cụt.", "seg": 3}
  ],
  "vocab": [
   {"en": "exhibit", "vi": "khu trưng bày (ở sở thú, bảo tàng)"}, {"en": "panda bear", "vi": "gấu trúc"},
   {"en": "sun bear", "vi": "gấu chó"}, {"en": "safari animals", "vi": "thú hoang châu Phi"},
   {"en": "iconic", "vi": "mang tính biểu tượng"}, {"en": "energetic / playful", "vi": "hiếu động / ham chơi"},
   {"en": "polar bear", "vi": "gấu Bắc Cực"}, {"en": "climate", "vi": "khí hậu"}
  ]
 },
 "segments": [
  {"title": "Sở thú San Diego và gấu trúc", "start": 0, "end": 71.5,
   "summary": "Anh rất thích đi sở thú. Anh đến từ San Diego, nơi có sở thú nổi tiếng thế giới. Con vật nổi tiếng nhất là gấu trúc, vợ anh rất thích, nhưng anh thấy chúng khá chán. Gấu trúc nổi tiếng vì dễ thương và vì chỉ một số sở thú được phép nuôi.",
   "lines": [
    L(0.0, INTRO + " You ready?", INTRO_VI + " Sẵn sàng chưa?"),
    L(9.0, "So today I'm going to talk about the zoo. This is a topic that I really like, because I've always liked going to the zoo.", "Hôm nay tôi sẽ nói về sở thú. Đây là chủ đề tôi rất thích, vì tôi luôn thích đi sở thú."),
    L(16.5, "I'm from San Diego, which has one of the best zoos in the world. The San Diego Zoo is famous for its animals and exhibits.", "Tôi đến từ San Diego, nơi có một trong những sở thú tốt nhất thế giới. Sở thú San Diego nổi tiếng nhờ các loài vật và khu trưng bày."),
    L(27.5, "I have many great memories from the zoo, and I hope that I get to go again soon.", "Tôi có nhiều kỷ niệm đẹp ở sở thú, và mong sớm được quay lại."),
    L(33.0, "Let's talk about the different animals that you can find at a big zoo like the San Diego Zoo.", "Hãy nói về những loài vật bạn có thể thấy ở một sở thú lớn như sở thú San Diego."),
    L(38.0, "Let's start with the most famous animal at the zoo: the panda bear. This animal is many people's favorite animal, including my wife's.", "Bắt đầu với con vật nổi tiếng nhất sở thú: gấu trúc. Đây là con vật yêu thích của nhiều người, kể cả vợ tôi."),
    L(48.5, "Honestly, I don't know why so many people love pandas, because they seem pretty boring to me. But I think people just find them cute and funny.", "Thật lòng tôi không hiểu sao nhiều người thích gấu trúc, vì tôi thấy chúng khá chán. Nhưng chắc mọi người thấy chúng dễ thương và buồn cười."),
    L(57.0, "They're also popular because only certain zoos are allowed to have them. Most zoos around the world don't have any pandas, actually. So that's another reason why the San Diego Zoo is really famous.", "Chúng nổi tiếng còn vì chỉ một số sở thú được phép nuôi. Thật ra phần lớn sở thú trên thế giới không có gấu trúc. Đó cũng là lý do sở thú San Diego rất nổi tiếng.")
   ],
   "questions": [
    Q("Chi tiết", "Where is the speaker from?", ["New York", "San Diego", "Hawaii", "Africa"], 1, "\"I'm from San Diego, which has one of the best zoos in the world.\"", [2]),
    Q("Chi tiết", "What does he think of pandas?", ["They are his favorite animal.", "They seem pretty boring to him, but his wife loves them.", "They are scary.", "They are too energetic."], 1, "\"This animal is many people's favorite animal, including my wife's. Honestly… they seem pretty boring to me.\"", [5, 6]),
    Q("Suy luận", "Why are pandas so popular, according to him?", ["They are very big and strong.", "People find them cute and funny, and only certain zoos can have them.", "They can do tricks.", "They are cheap to see."], 1, "\"People just find them cute and funny. They're also popular because only certain zoos are allowed to have them.\"", [6, 7])
   ]},
  {"title": "Gấu chó và thú hoang châu Phi", "start": 71.5, "end": 135.0,
   "summary": "Anh thích những loài gấu khác hơn: hồi đại học anh làm dự án về gấu chó, loài gấu nhỏ hay leo cây. Khu thú châu Phi (voi, sư tử, tê giác, hươu cao cổ) rất đông khách vì trẻ em đã thấy chúng trong phim, sách. Sư tử ở sở thú chỉ nằm ngủ, còn voi thì năng động, vung vòi rất vui.",
   "lines": [
    L(71.5, "However, I like other types of bears more.", "Tuy nhiên, tôi thích các loài gấu khác hơn."),
    L(74.5, "When I was in college, I took an animal biology class, and for one of my projects I studied the sun bear.", "Hồi đại học, tôi học môn sinh học động vật, và trong một dự án tôi nghiên cứu về gấu chó."),
    L(82.5, "This is one of my favorite animals, because it's a really unique type of bear. It's smaller than other bears, and it spends a lot of its time climbing trees, which I think is pretty cool.", "Đây là một trong những con vật tôi thích nhất vì nó là loài gấu rất đặc biệt: nhỏ hơn các loài gấu khác và dành nhiều thời gian leo cây, tôi thấy rất thú vị."),
    L(95.0, "All right, moving on to safari animals: there are elephants, lions, rhinoceroses, giraffes and a lot of other species.", "Tiếp theo là thú hoang châu Phi: voi, sư tử, tê giác, hươu cao cổ và nhiều loài khác."),
    L(102.5, "These exhibits are some of the most popular ones at many zoos, because these animals are so iconic.", "Những khu này đông khách nhất ở nhiều sở thú vì các loài vật này rất mang tính biểu tượng."),
    L(110.0, "Children love watching movies and reading books about the wild animals in Africa, so of course they want to see them in real life too.", "Trẻ em thích xem phim và đọc sách về thú hoang châu Phi, nên tất nhiên các em cũng muốn thấy chúng ngoài đời."),
    L(118.5, "I've always liked the big cat animals, such as lions, but honestly, they don't do much when you see them at the zoo. They're always just lying down or sleeping.", "Tôi luôn thích họ mèo lớn như sư tử, nhưng thật ra ở sở thú chúng chẳng làm gì nhiều, lúc nào cũng nằm hoặc ngủ."),
    L(128.5, "The elephants are more active, and it's always fun to watch them swing their trunks around.", "Voi thì năng động hơn, xem chúng vung vòi lúc nào cũng vui.")
   ],
   "questions": [
    Q("Chi tiết", "Which animal did he study for a college project?", ["The panda bear", "The sun bear", "The polar bear", "The lion"], 1, "\"For one of my projects I studied the sun bear.\"", [1]),
    Q("Chi tiết", "What makes the sun bear unique?", ["It is the biggest bear.", "It is smaller than other bears and spends a lot of time climbing trees.", "It lives in the Arctic.", "It only eats bamboo."], 1, "\"It's smaller than other bears, and it spends a lot of its time climbing trees.\"", [2]),
    Q("Suy luận", "Why do children want to see safari animals?", ["They are cheap to see.", "They have watched movies and read books about them.", "They can touch them.", "Their teachers make them."], 1, "\"Children love watching movies and reading books about the wild animals in Africa, so of course they want to see them in real life too.\"", [5]),
    Q("Chi tiết", "What are the lions usually doing at the zoo?", ["Running and playing", "Lying down or sleeping", "Climbing trees", "Swimming"], 1, "\"They're always just lying down or sleeping.\" Voi mới là loài năng động.", [6, 7])
   ]},
  {"title": "Khỉ, khỉ đột, gấu Bắc Cực và chim cánh cụt", "start": 135.0, "end": 210.0,
   "summary": "Khỉ nhỏ rất hiếu động, đu từ cây này sang cây khác. Khỉ đột trầm hơn, nhưng đôi khi lại sát tấm kính nhìn thẳng vào bạn, khá đáng sợ. Khu Bắc Cực có gấu trắng, khí hậu hoàn toàn khác với băng, đá và nước lạnh. Có nơi nuôi cả chim cánh cụt, một trong những loài anh thích nhất.",
   "lines": [
    L(135.0, "Other popular attractions at the zoo are the monkeys, gorillas and those types of animals.", "Những điểm thu hút khác ở sở thú là khỉ, khỉ đột và các loài tương tự."),
    L(140.0, "There are usually some different types of small monkeys that are really energetic and playful. You can always see them swinging from tree to tree and playing with each other.", "Thường có vài loài khỉ nhỏ rất hiếu động và ham chơi. Lúc nào cũng thấy chúng đu từ cây này sang cây khác và chơi với nhau."),
    L(152.5, "The gorillas, on the other hand, are usually calmer, but sometimes they get really close to the glass and look right at you. It's actually kind of scary, because it feels like they can reach out and grab you.", "Ngược lại, khỉ đột thường điềm tĩnh hơn, nhưng đôi khi chúng sát tấm kính và nhìn thẳng vào bạn. Thật ra khá đáng sợ, vì cảm giác như chúng có thể với tay ra tóm lấy bạn."),
    L(167.0, "One other exhibit that's usually pretty popular is the Arctic exhibit. This is where they have the polar bears.", "Một khu khác cũng thường rất đông là khu Bắc Cực, nơi có gấu trắng."),
    L(174.0, "This exhibit is way different from the other exhibits, because it's a completely different climate: it's ice, rocks and cold water.", "Khu này khác hẳn các khu khác vì khí hậu hoàn toàn khác: băng, đá và nước lạnh."),
    L(181.5, "Some zoos also have penguins as well, which are some of the funnest animals to watch. They constantly jump in and out of the water, and you get to see the cool way that they swim.", "Một số sở thú còn có chim cánh cụt, một trong những loài xem vui nhất. Chúng liên tục nhảy lên nhảy xuống nước, và bạn được thấy cách chúng bơi rất hay."),
    L(196.5, "Penguins are definitely some of my favorite animals. All right, that's all for today. Leave a comment down below and tell me what your favorite animal is. I'll see you next time.", "Chim cánh cụt chắc chắn là một trong những loài tôi thích nhất. Hôm nay vậy thôi. Hãy bình luận cho tôi biết con vật bạn thích nhất. Hẹn gặp lại.")
   ],
   "questions": [
    Q("Chi tiết", "How does he describe the small monkeys?", ["Calm and quiet", "Energetic and playful", "Scary and dangerous", "Always sleeping"], 1, "\"Small monkeys that are really energetic and playful.\" Khỉ đột mới là loài \"calmer\".", [1, 2]),
    Q("Suy luận", "Why can the gorillas be kind of scary?", ["They make loud noises.", "They come close to the glass and look right at you, as if they could grab you.", "They throw things.", "They are bigger than elephants."], 1, "\"Sometimes they get really close to the glass and look right at you… it feels like they can reach out and grab you.\"", [2]),
    Q("Chi tiết", "What is the Arctic exhibit like?", ["Hot and sandy", "Ice, rocks and cold water", "Full of trees", "Like a farm"], 1, "\"It's a completely different climate: it's ice, rocks and cold water.\" Khu này có gấu trắng.", [3, 4]),
    Q("Chi tiết", "What do penguins constantly do?", ["Sleep on the rocks", "Jump in and out of the water", "Climb trees", "Eat fish from visitors"], 1, "\"They constantly jump in and out of the water.\"", [5])
   ]}
 ]})

# ---------------- 4. Fears ----------------
videos.append({
 "id": "a2-fears", "youtubeId": "M25ieTfZ1eI", "title": "A2 English Listening Practice — Fears", "duration": "3:56",
 "summary": {
  "oneLine": "Những nỗi sợ phổ biến: độ cao, nhện, gián, bóng tối và chú hề — và người nói sợ cái nào.",
  "overview": "Nỗi sợ là chuyện rất riêng: điều người này sợ, người khác lại không. Người nói đi qua các nỗi sợ phổ biến: sợ độ cao (gần một nửa người anh quen), sợ đi máy bay, sợ nhện và côn trùng (anh chỉ sợ nhện thật to, nhưng ghét gián nhất), sợ bóng tối (người lớn chỉ sợ khi ở một mình trong rừng ban đêm), và sợ chú hề (cả người lớn cũng sợ, một phần vì phim kinh dị).",
  "points": [
   {"text": "Nỗi sợ mang tính cá nhân. Sợ độ cao là tự nhiên; anh chỉ hơi lo khi máy bay cất và hạ cánh.", "seg": 1},
   {"text": "Sợ nhện có thể rất dữ dội; anh chỉ sợ nhện to, nhưng không chịu nổi gián.", "seg": 2},
   {"text": "Ai cũng hơi sợ bóng tối trong vài tình huống. Sợ chú hề không chỉ ở trẻ em; anh không sợ nhưng không thích chúng.", "seg": 3}
  ],
  "vocab": [
   {"en": "afraid of / scared of", "vi": "sợ"}, {"en": "heights", "vi": "độ cao"},
   {"en": "edge", "vi": "mép, rìa"}, {"en": "takeoff / landing", "vi": "cất cánh / hạ cánh"},
   {"en": "terrified", "vi": "khiếp sợ"}, {"en": "freaked out", "vi": "hoảng sợ, phát hoảng"},
   {"en": "creepy", "vi": "rùng rợn"}, {"en": "clown", "vi": "chú hề"}
  ]
 },
 "segments": [
  {"title": "Nỗi sợ là chuyện riêng; sợ độ cao và đi máy bay", "start": 0, "end": 86.0,
   "summary": "Có rất nhiều nỗi sợ, và mỗi người sợ một kiểu, nên nỗi sợ là chuyện rất cá nhân. Sợ độ cao rất phổ biến, gần một nửa người anh quen, và là điều tự nhiên vì ở trên cao thường nguy hiểm. Có người sợ đến mức ghét đi máy bay. Anh thì không sợ độ cao lắm, chỉ hơi lo lúc máy bay cất và hạ cánh.",
   "lines": [
    L(0.0, INTRO + SUB, INTRO_VI + SUB_VI),
    L(17.0, "So today I'm going to talk about fears. This is an interesting topic, because there are so many fears that exist.", "Hôm nay tôi sẽ nói về nỗi sợ. Đây là chủ đề thú vị vì có rất nhiều loại nỗi sợ."),
    L(25.0, "Some people are afraid of some things that other people have no problem with. That's why I think that fear is a very personal thing.", "Có người sợ những thứ mà người khác chẳng thấy sao cả. Vì vậy tôi nghĩ nỗi sợ là chuyện rất cá nhân."),
    L(34.5, "Let's start with one of the most common fears: heights. I would guess that almost half of the people that I know are afraid of heights.", "Bắt đầu với một nỗi sợ phổ biến nhất: sợ độ cao. Tôi đoán gần một nửa số người tôi quen sợ độ cao."),
    L(45.5, "This is a really natural thing, though, because being up high often means danger. Anybody would be afraid of falling from a high place.", "Nhưng đây là điều rất tự nhiên, vì ở trên cao thường nghĩa là nguy hiểm. Ai cũng sợ ngã từ trên cao."),
    L(56.5, "However, some people have a more extreme fear of heights. They usually hate flying, and they never walk near the edge of high places.", "Tuy nhiên, có người sợ độ cao ở mức cực độ. Họ thường ghét đi máy bay và không bao giờ đi gần mép những chỗ cao."),
    L(66.0, "I don't usually have a problem with heights, but there have been times when I got a little nervous when I looked over the edge of a high place.", "Tôi thường không gặp vấn đề với độ cao, nhưng có lúc tôi hơi lo khi nhìn xuống từ mép một chỗ cao."),
    L(74.0, "But I don't have any fear of flying, except sometimes during takeoff and landing. How about you? Are you afraid of heights or flying?", "Nhưng tôi không sợ đi máy bay, trừ đôi khi lúc cất cánh và hạ cánh. Còn bạn? Bạn có sợ độ cao hay đi máy bay không?")
   ],
   "questions": [
    Q("Ý chính", "Why does he think fear is a very personal thing?", ["Because nobody talks about it.", "Because some people are afraid of things that others have no problem with.", "Because only children have fears.", "Because fears never change."], 1, "\"Some people are afraid of some things that other people have no problem with. That's why I think that fear is a very personal thing.\"", [2]),
    Q("Chi tiết", "How many of the people he knows are afraid of heights, he guesses?", ["Very few", "Almost half", "Almost everyone", "Nobody"], 1, "\"I would guess that almost half of the people that I know are afraid of heights.\"", [3]),
    Q("Chi tiết", "When does he sometimes feel nervous on a plane?", ["During the whole flight", "During takeoff and landing", "When he eats", "Never"], 1, "\"I don't have any fear of flying, except sometimes during takeoff and landing.\"", [7])
   ]},
  {"title": "Nhện và gián", "start": 86.0, "end": 140.0,
   "summary": "Sợ nhện, hay côn trùng nói chung, là nỗi sợ rất phổ biến và có thể rất dữ dội: có người thấy con nhện nhỏ là hét lên chạy mất. Anh không sợ mọi con nhện, chỉ sợ nhện thật to. Thứ anh sợ hơn cả nhện là gián: biết chúng không làm hại được mình, nhưng thấy con gián to trong phòng là anh hoảng.",
   "lines": [
    L(86.0, "All right, another really common fear is the fear of spiders, or bugs in general.", "Một nỗi sợ rất phổ biến khác là sợ nhện, hay côn trùng nói chung."),
    L(93.0, "If you or someone you know has this fear, then you know it can be a really intense fear. For some people, if they see even just a little spider in their room, they run away screaming.", "Nếu bạn hay người quen có nỗi sợ này, bạn biết nó có thể rất dữ dội. Có người chỉ cần thấy một con nhện nhỏ trong phòng là hét lên bỏ chạy."),
    L(106.0, "I'm not terrified of all spiders, but if there's a really big spider, then I'm definitely afraid. I think most people in the world would be afraid of a really big spider.", "Tôi không khiếp sợ mọi con nhện, nhưng nhện thật to thì chắc chắn tôi sợ. Tôi nghĩ hầu hết mọi người đều sợ một con nhện thật to."),
    L(118.5, "One thing that scares me more than spiders is cockroaches. For me, these are the worst.", "Thứ làm tôi sợ hơn nhện là gián. Với tôi, chúng là tệ nhất."),
    L(125.0, "I know that they can't hurt me, but I just really hate them. If I see a big cockroach in my room or in the bathroom, I get pretty freaked out. I can't handle cockroaches.", "Tôi biết chúng không làm hại được tôi, nhưng tôi rất ghét chúng. Thấy con gián to trong phòng hay nhà tắm là tôi hoảng. Tôi không chịu nổi gián.")
   ],
   "questions": [
    Q("Chi tiết", "What kind of spiders is he afraid of?", ["All spiders", "Only really big spiders", "Only small spiders", "No spiders at all"], 1, "\"I'm not terrified of all spiders, but if there's a really big spider, then I'm definitely afraid.\"", [2]),
    Q("Chi tiết", "What scares him more than spiders?", ["Snakes", "Cockroaches", "Dogs", "Bees"], 1, "\"One thing that scares me more than spiders is cockroaches.\"", [3]),
    Q("Từ trong ngữ cảnh", "\"I get pretty freaked out\" means he…", ["feels very calm", "becomes very scared and upset", "laughs a lot", "gets angry at people"], 1, "\"Freaked out\" = hoảng sợ, phát hoảng. Câu sau: \"I can't handle cockroaches.\"", [4])
   ]},
  {"title": "Bóng tối và chú hề", "start": 140.0, "end": 224.0,
   "summary": "Ai cũng sợ bóng tối một chút. Người lớn thường không sợ, trừ vài tình huống như ở một mình trong rừng ban đêm. Sợ chú hề rất phổ biến, không chỉ ở trẻ em mà cả người lớn, vì chúng trông rùng rợn và có nhiều phim về chú hề sát nhân. Anh không sợ chú hề nhưng cũng không thích chúng.",
   "lines": [
    L(140.0, "All right, so another common fear is the fear of the dark. I think that everyone has at least a little fear of the dark.", "Một nỗi sợ phổ biến khác là sợ bóng tối. Tôi nghĩ ai cũng sợ bóng tối ít nhiều."),
    L(146.5, "Of course, most adults aren't super afraid of the dark in most situations, but in some situations they can be afraid. For example, if you're alone in a forest at night, I'm sure you'll be at least a little afraid of the dark.", "Tất nhiên, phần lớn người lớn không quá sợ bóng tối trong hầu hết tình huống, nhưng trong vài tình huống thì có. Ví dụ, nếu bạn ở một mình trong rừng ban đêm, chắc chắn bạn sẽ hơi sợ."),
    L(165.0, "I'm not that scared of the dark, but obviously I might get a little nervous if I'm alone in a dark forest or something.", "Tôi không sợ bóng tối lắm, nhưng tất nhiên tôi có thể hơi lo nếu ở một mình trong khu rừng tối."),
    L(174.0, "Okay, lastly, let's talk about the fear of clowns. This is a really popular one, and it's not just a childhood fear — a lot of adults are afraid of clowns too.", "Cuối cùng, hãy nói về nỗi sợ chú hề. Đây là nỗi sợ rất phổ biến, và không chỉ là nỗi sợ thời thơ ấu: nhiều người lớn cũng sợ chú hề."),
    L(184.0, "I've never had a problem with this fear, but I know several people that do.", "Tôi chưa bao giờ có nỗi sợ này, nhưng tôi biết vài người có."),
    L(188.0, "I can understand why people might be afraid of them, because they look really creepy. And of course, there are several movies that feature killer clowns, which also contribute to people's fear of clowns.", "Tôi hiểu vì sao người ta sợ, vì trông chúng rất rùng rợn. Và tất nhiên có vài bộ phim về chú hề sát nhân, khiến người ta càng sợ chú hề."),
    L(202.0, "Even though I'm not afraid of clowns, I don't really like them.", "Dù không sợ chú hề, tôi cũng không thích chúng lắm."),
    L(206.0, "All right, that's all for today. Leave a comment and tell me what your greatest fear is, and remember to subscribe to the channel, click on the bell and follow us on Instagram for more English tips and lessons. I'll see you next time.", "Hôm nay vậy thôi. Hãy bình luận nỗi sợ lớn nhất của bạn, và nhớ đăng ký kênh, bấm chuông, theo dõi trên Instagram để có thêm mẹo và bài học tiếng Anh. Hẹn gặp lại.")
   ],
   "questions": [
    Q("Chi tiết", "In which situation might adults be afraid of the dark?", ["At home with the lights off", "Alone in a forest at night", "At the cinema", "In a car"], 1, "\"For example, if you're alone in a forest at night, I'm sure you'll be at least a little afraid of the dark.\"", [1]),
    Q("Chi tiết", "Is the fear of clowns only a childhood fear?", ["Yes, only children are afraid of clowns.", "No, a lot of adults are afraid of clowns too.", "Nobody is afraid of clowns.", "Only he is afraid of clowns."], 1, "\"It's not just a childhood fear. A lot of adults are afraid of clowns too.\"", [3]),
    Q("Suy luận", "Why might people be afraid of clowns?", ["Clowns are very loud.", "They look creepy, and movies about killer clowns add to the fear.", "Clowns are always angry.", "Clowns are dangerous in real life."], 1, "\"They look really creepy… several movies that feature killer clowns… also contribute to people's fear of clowns.\"", [5]),
    Q("Chi tiết", "How does he feel about clowns?", ["He is very afraid of them.", "He is not afraid of them, but he doesn't really like them.", "He loves clowns.", "He wants to be a clown."], 1, "\"Even though I'm not afraid of clowns, I don't really like them.\"", [4, 6])
   ]}
 ]})

# ---------------- 5. Road Trips ----------------
videos.append({
 "id": "a2-road-trips", "youtubeId": "wUKvSlx95xc", "title": "A2 English Listening Practice — Road Trips", "duration": "3:34",
 "summary": {
  "oneLine": "Đi road trip ở Mỹ: cần xe tốt, nhạc hay; đường cao tốc, trạm dừng chân, quán ăn ven đường và cảm giác tự do.",
  "overview": "Road trip là đi xa bằng ô tô, rất phổ biến ở Mỹ. Người ta đi vì không muốn trả tiền vé máy bay, muốn ngắm cảnh dọc đường, hoặc thích sự tự do. Điều đầu tiên cần là một chiếc xe đáng tin cậy: có lần xe nhà anh hỏng giữa đường đi Idaho. Nhạc và podcast giúp chuyến đi vui hơn. Mỹ hợp để đi road trip nhờ hệ thống đường cao tốc tốt, có nhiều trạm dừng chân, nhà nghỉ, quán ăn ven đường. Điều anh thích nhất là cảm giác tự do.",
  "points": [
   {"text": "Road trip = đi xa bằng ô tô. Lý do: tránh vé máy bay, ngắm cảnh, thích tự do lái xe.", "seg": 1},
   {"text": "Cần xe đáng tin cậy (xe hỏng giữa đường đi Idaho); nhạc hay hoặc podcast cho chuyến đi dài.", "seg": 2},
   {"text": "Đường cao tốc tốt, trạm dừng chân, nhà nghỉ, quán ăn ven đường; và cảm giác tự do.", "seg": 3}
  ],
  "vocab": [
   {"en": "road trip", "vi": "chuyến đi bằng ô tô đường dài"}, {"en": "destination", "vi": "điểm đến"},
   {"en": "reliable", "vi": "đáng tin cậy"}, {"en": "break down", "vi": "(xe) hỏng"},
   {"en": "mechanic", "vi": "thợ sửa xe"}, {"en": "highway", "vi": "đường cao tốc"},
   {"en": "rest stop", "vi": "trạm dừng chân"}, {"en": "diner", "vi": "quán ăn bình dân kiểu Mỹ"}
  ]
 },
 "segments": [
  {"title": "Road trip là gì và vì sao người Mỹ thích", "start": 0, "end": 62.0,
   "summary": "Road trip là đi một quãng đường xa bằng ô tô. Kiểu du lịch này rất phổ biến ở Mỹ: có người không muốn trả tiền vé máy bay, có người muốn ngắm cảnh trên đường tới nơi, có người chỉ đơn giản thích sự tự do khi lái xe. Anh đã đi nhiều chuyến và mong đi thêm nữa.",
   "lines": [
    L(0.0, INTRO + SUB, INTRO_VI + SUB_VI),
    L(17.5, "So today I'm going to talk about road trips. This is one of my favorite topics, because I love road trips.", "Hôm nay tôi sẽ nói về road trip. Đây là một chủ đề tôi rất thích, vì tôi mê road trip."),
    L(25.0, "In case you don't know this term, a road trip is when you travel a long distance by car.", "Nếu bạn chưa biết thuật ngữ này, road trip là khi bạn đi một quãng đường dài bằng ô tô."),
    L(30.5, "Let's talk about some different kinds of road trips and how Americans usually take road trips.", "Hãy nói về vài kiểu road trip và cách người Mỹ thường đi road trip."),
    L(37.5, "So, this type of traveling is really popular in the US. People take road trips for several different reasons.", "Kiểu du lịch này rất phổ biến ở Mỹ. Người ta đi road trip vì nhiều lý do khác nhau."),
    L(45.0, "Maybe they don't want to pay for a flight, maybe they want to see some sights on the way to their destination, or maybe they just like the freedom of driving.", "Có thể họ không muốn trả tiền vé máy bay, có thể họ muốn ngắm cảnh trên đường tới điểm đến, hoặc đơn giản là thích sự tự do khi lái xe."),
    L(54.0, "I've taken many road trips throughout the years, and I hope I can take many more in the future.", "Tôi đã đi nhiều chuyến road trip qua các năm, và mong sẽ đi thêm nhiều nữa.")
   ],
   "questions": [
    Q("Từ trong ngữ cảnh", "What is a \"road trip\"?", ["A short walk in the city", "Traveling a long distance by car", "A trip by train", "A business trip by plane"], 1, "\"A road trip is when you travel a long distance by car.\"", [2]),
    Q("Chi tiết", "Which reason for taking a road trip does he NOT mention?", ["They don't want to pay for a flight.", "They want to save time.", "They want to see some sights on the way.", "They like the freedom of driving."], 1, "Anh nêu ba lý do: không muốn trả tiền vé máy bay, muốn ngắm cảnh, thích tự do. Anh không nhắc tới việc tiết kiệm thời gian.", [5]),
    Q("Chi tiết", "Where are road trips really popular, according to him?", ["In Europe", "In the US", "In Asia", "Everywhere except the US"], 1, "\"This type of traveling is really popular in the US.\"", [4])
   ]},
  {"title": "Xe đáng tin cậy và nhạc cho chuyến đi", "start": 62.0, "end": 116.0,
   "summary": "Điều đầu tiên cần cho một chuyến road trip là xe đáng tin cậy. Có lần gia đình anh lái từ Nam California đến bang Idaho, đi được nửa đường thì xe hỏng: phải mang đi sửa và thuê xe khác để đi tiếp, một thảm họa. Điều quan trọng thứ hai là nhạc hay hoặc giải trí khác cho những giờ lái dài; anh còn nghe podcast.",
   "lines": [
    L(62.0, "So, the first thing you need if you want to have a good road trip is a reliable car. If you don't have a reliable car, you're taking a big risk.", "Điều đầu tiên bạn cần cho một chuyến road trip tốt là một chiếc xe đáng tin cậy. Không có xe tốt là bạn đang mạo hiểm lớn."),
    L(70.5, "One time, my family and I drove from Southern California to the state of Idaho, but around halfway there, our car broke down.", "Có lần gia đình tôi lái xe từ Nam California tới bang Idaho, nhưng đi được khoảng nửa đường thì xe hỏng."),
    L(80.0, "We had to take it to a mechanic and then rent a new car to finish the trip. It was a complete disaster, all because we didn't have a reliable car.", "Chúng tôi phải mang xe đi sửa rồi thuê xe khác để đi nốt. Đúng là một thảm họa, chỉ vì không có xe đáng tin cậy."),
    L(88.5, "So make sure you've got a good car if you want to take a trip like that.", "Nên hãy chắc chắn bạn có xe tốt nếu muốn đi một chuyến như vậy."),
    L(93.5, "Another thing that many people consider important is having good road trip music. If you're going to drive many hours, you probably want to have some good music or other entertainment.", "Một điều khác nhiều người coi là quan trọng là có nhạc hay cho chuyến đi. Nếu phải lái nhiều giờ, chắc bạn muốn có nhạc hay hoặc thứ gì đó để giải trí."),
    L(104.0, "If you have this, your road trip will probably be more fun and more exciting. Sometimes I also listen to podcasts while I'm driving.", "Có những thứ đó, chuyến đi sẽ vui và hào hứng hơn. Đôi khi tôi còn nghe podcast khi lái xe.")
   ],
   "questions": [
    Q("Chi tiết", "What happened on the trip to Idaho?", ["They got lost.", "Their car broke down around halfway there.", "They ran out of money.", "It snowed heavily."], 1, "\"Around halfway there, our car broke down.\"", [1]),
    Q("Chi tiết", "What did they do after the car broke down?", ["They went back home.", "They took it to a mechanic and rented a new car.", "They took a plane.", "They waited for a friend."], 1, "\"We had to take it to a mechanic and then rent a new car to finish the trip.\"", [2]),
    Q("Từ trong ngữ cảnh", "A \"reliable\" car is a car that…", ["is very fast", "works well and doesn't break down", "is very expensive", "is new and shiny"], 1, "\"Reliable\" = đáng tin cậy. Câu chuyện xe hỏng giữa đường cho thấy không có xe đáng tin cậy thì rất mạo hiểm.", [0, 2]),
    Q("Chi tiết", "Besides music, what does he sometimes listen to while driving?", ["The news", "Podcasts", "Audiobooks", "English lessons"], 1, "\"Sometimes I also listen to podcasts while I'm driving.\"", [5])
   ]},
  {"title": "Đường cao tốc, trạm dừng, quán ăn và sự tự do", "start": 116.0, "end": 202.0,
   "summary": "Mỹ là nơi tuyệt vời để đi ô tô vì có hệ thống đường cao tốc tốt, nối cả nước và được bảo trì tốt. Dọc đường có nhiều trạm dừng chân, nhà nghỉ và quán ăn. Anh thích dừng ở quán ăn giữa chốn hoang vu để ăn một bữa no và gặp người thú vị. Ở trạm dừng chân bạn có thể nghỉ, duỗi chân, đi vệ sinh, mua đồ ăn vặt. Điều anh thích nhất ở road trip là cảm giác tự do.",
   "lines": [
    L(116.0, "So, one reason why the US is such a great place to travel by car is that it has a good highway system.", "Một lý do khiến Mỹ là nơi tuyệt vời để đi ô tô là có hệ thống đường cao tốc tốt."),
    L(122.5, "The whole country is connected by highways, so you can easily travel anywhere, and most of these highways are pretty well maintained.", "Cả nước được nối bằng đường cao tốc, nên bạn có thể dễ dàng đi bất cứ đâu, và phần lớn đường được bảo trì khá tốt."),
    L(131.0, "Also, the US has many convenient places for road trippers, such as rest stops, motels and diners, all along the highways.", "Ngoài ra, Mỹ có nhiều chỗ tiện lợi cho người đi road trip như trạm dừng chân, nhà nghỉ, quán ăn dọc các tuyến cao tốc."),
    L(139.0, "I've always loved stopping at diners in the middle of nowhere after driving for hours, and enjoying a big, hearty meal. You can encounter some really interesting people at these roadside diners.", "Tôi luôn thích dừng ở những quán ăn giữa chốn hoang vu sau nhiều giờ lái xe và thưởng thức một bữa thật no. Bạn có thể gặp những người rất thú vị ở các quán ăn ven đường này."),
    L(153.0, "And as I mentioned, we also have many rest stops along the highways. If you get tired and need a break, you can stop at one of these rest stops and stretch your legs.", "Như tôi đã nói, dọc cao tốc có nhiều trạm dừng chân. Nếu mệt và cần nghỉ, bạn có thể dừng lại và duỗi chân."),
    L(163.0, "These stops also have restrooms, and you can usually buy snacks from vending machines there.", "Những trạm này cũng có nhà vệ sinh, và thường có máy bán đồ ăn vặt."),
    L(168.0, "One last thing that's so cool about road trips is that they give you a sense of freedom. It feels really cool to be driving down the highway with the ability to go anywhere you want.", "Một điều tuyệt nữa về road trip là cảm giác tự do. Lái xe trên cao tốc và có thể đi bất cứ đâu mình muốn thật tuyệt."),
    L(181.0, "This is one of my favorite aspects of road trips.", "Đây là một trong những điều tôi thích nhất ở road trip."),
    L(184.0, "All right, that's all for today. Leave a comment and tell me if you've ever taken a road trip, and remember to subscribe to the channel, click on the bell and follow us on Instagram for more English tips and lessons. I'll see you next time.", "Hôm nay vậy thôi. Hãy bình luận cho tôi biết bạn đã từng đi road trip chưa, và nhớ đăng ký kênh, bấm chuông, theo dõi trên Instagram để có thêm mẹo và bài học. Hẹn gặp lại.")
   ],
   "questions": [
    Q("Chi tiết", "Why is the US a great place to travel by car?", ["Gas is free.", "It has a good highway system.", "There is no traffic.", "Cars are cheap to rent."], 1, "\"It has a good highway system. The whole country is connected by highways.\"", [0, 1]),
    Q("Chi tiết", "What can you do at rest stops?", ["Sleep in a hotel room", "Take a break, stretch your legs, use the restroom and buy snacks", "Repair your car", "Buy gas only"], 1, "\"You can stop at one of these rest stops and stretch your legs. These stops also have restrooms… snacks from vending machines.\"", [4, 5]),
    Q("Chi tiết", "What does he love doing at diners?", ["Working on his laptop", "Enjoying a big, hearty meal after driving for hours", "Buying souvenirs", "Sleeping"], 1, "\"Stopping at diners in the middle of nowhere after driving for hours and enjoying a big hearty meal.\"", [3]),
    Q("Ý chính", "What is one of his favorite aspects of road trips?", ["Saving money", "The sense of freedom", "Meeting famous people", "Driving very fast"], 1, "\"They give you a sense of freedom… This is one of my favorite aspects of road trips.\"", [6, 7])
   ]}
 ]})

for v in videos:
    v["topic"] = "doi-song"
    for i, s in enumerate(v["segments"], 1):
        s["id"] = i
    v = {k: v[k] for k in ("id", "topic", "youtubeId", "title", "duration", "summary", "segments")}
    json.dump(v, open(os.path.join(OUT, v["id"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", v["id"])
