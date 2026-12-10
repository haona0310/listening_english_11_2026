"""Đợt 2: 5 video A2 (kênh Listening Time) — Seasons, Dentist, Happiness, Coffee, Names.
Transcript lấy từ bảng Transcript của YouTube (phụ đề tự động tiếng Anh), đã sửa chính tả và chấm câu."""
import json, os
OUT = os.path.join(os.path.dirname(__file__), '..', 'data', 'videos')
INTRO = "Hey everybody, welcome to this A2 English listening practice video. You can use this video to practice your listening and comprehension as I speak."
INTRO_VI = "Chào mọi người, chào mừng đến với video luyện nghe tiếng Anh A2. Bạn có thể dùng video này để luyện nghe và hiểu khi tôi nói."
SUB = " Before we start, remember to subscribe to the channel, click on the bell and follow us on Instagram. You ready?"
SUB_VI = " Trước khi bắt đầu, nhớ đăng ký kênh, bấm chuông và theo dõi trên Instagram nhé. Sẵn sàng chưa?"
OUTRO_POD = "Okay, that's all for today. Remember to download the Listening Time podcast and become a member at patreon.com/listeningtime. Also, subscribe to the channel, click on the bell and follow us on Instagram. I'll see you next time."
OUTRO_POD_VI = "Hôm nay vậy thôi. Nhớ tải podcast Listening Time và đăng ký thành viên tại patreon.com/listeningtime. Đăng ký kênh, bấm chuông và theo dõi trên Instagram nhé. Hẹn gặp lại."

def Q(type_, q, opts, ans, explain, clue):
    return {"type": type_, "q": q, "options": opts, "answer": ans, "explain": explain, "clue": clue}
def L(t, en, vi):
    return {"t": t, "en": en, "vi": vi}

videos = []

# ---------------- 6. Seasons ----------------
videos.append({
 "id": "a2-seasons", "youtubeId": "GH7x5w7mtjE", "title": "A2 English Listening Practice — Seasons", "duration": "4:34",
 "summary": {
  "oneLine": "Bốn mùa: xuân mang lại sự sống, hè là mùa anh thích nhất, thu lá đổi màu ở Oregon, đông có thể khổ sở hoặc tuyệt vời.",
  "overview": "Người nói đi qua bốn mùa. Mùa xuân là mùa của sự sống, nhưng chỉ đẹp ở một số vùng; anh thấy mùa xuân thật sự lần đầu ở Oregon, và thích nhất là ngày dài ra. Mùa hè là mùa anh yêu thích (nắng, ngày dài), dù trên 40 độ là quá nóng; trẻ con thích vì được nghỉ hè khoảng hai tháng rưỡi. Mùa thu (fall/autumn) ở Oregon lá chuyển đỏ, cam, vàng từ cuối tháng 9. Mùa đông lạnh và vất vả ở xứ lạnh, nhưng nơi anh sống thì ấm, không có tuyết.",
  "points": [
   {"text": "Có 4 mùa; \"fall\" còn gọi là \"autumn\". Mùa xuân mang lại sự sống, đẹp nhất ở vùng phía bắc nước Mỹ; anh thích nhất là ngày dài ra.", "seg": 1},
   {"text": "Mùa hè là mùa anh thích nhất; trên 40°C thì quá nóng; trẻ con nghỉ hè khoảng 2,5 tháng.", "seg": 2},
   {"text": "Mùa thu ở Oregon lá đổi màu đỏ, cam, vàng. Mùa đông khổ sở hay tuyệt vời là tùy bạn là ai và ở đâu.", "seg": 3}
  ],
  "vocab": [
   {"en": "fall / autumn", "vi": "mùa thu"}, {"en": "bloom", "vi": "nở hoa"},
   {"en": "region", "vi": "vùng"}, {"en": "landscape", "vi": "phong cảnh"},
   {"en": "daylight saving time", "vi": "giờ mùa hè (vặn đồng hồ sớm 1 tiếng)"}, {"en": "summer break", "vi": "kỳ nghỉ hè"},
   {"en": "mild", "vi": "ôn hòa, không quá lạnh"}, {"en": "miserable", "vi": "khổ sở"}
  ]
 },
 "segments": [
  {"title": "Bốn mùa và mùa xuân", "start": 0, "end": 93.0,
   "summary": "Có bốn mùa: xuân, hạ, thu, đông; mùa thu trong tiếng Anh gọi là \"fall\" hoặc \"autumn\". Mùa xuân là mùa của sự sống, hoa nở, cây ra lá mới, nhưng chỉ thật sự đẹp ở một số vùng như phía bắc nước Mỹ. Anh thấy mùa xuân thật sự lần đầu khi sống ở Oregon. Điều anh thích nhất ở mùa xuân là ngày dài ra.",
   "lines": [
    L(0.0, INTRO + " You ready?", INTRO_VI + " Sẵn sàng chưa?"),
    L(10.5, "So today I'm going to talk about the seasons. Of course, there are four main seasons that exist: spring, summer, fall and winter.", "Hôm nay tôi sẽ nói về các mùa. Tất nhiên có bốn mùa chính: xuân, hạ, thu và đông."),
    L(19.0, "In English, the fall season is also called autumn, so you can hear some people say \"fall\" and other people say \"autumn\".", "Trong tiếng Anh, mùa thu còn gọi là \"autumn\", nên bạn sẽ nghe có người nói \"fall\", có người nói \"autumn\"."),
    L(27.0, "Let's talk about some of the differences between the four seasons.", "Hãy nói về những khác biệt giữa bốn mùa."),
    L(31.5, "Spring is universally known as the season that brings life. This is the time of year when the flowers bloom and the trees fill with new leaves.", "Mùa xuân được biết đến khắp nơi là mùa mang lại sự sống. Đây là lúc hoa nở và cây cối phủ đầy lá non."),
    L(42.5, "In some regions, spring is a really beautiful season, but in other places spring isn't so exciting.", "Ở một số vùng, mùa xuân rất đẹp, nhưng ở nơi khác thì mùa xuân chẳng có gì đặc biệt."),
    L(50.0, "For example, if you live in the northern regions of the US, spring is usually a really beautiful time of year, but if you live in other parts of the US, there isn't much difference between spring and the other seasons.", "Ví dụ, nếu bạn sống ở vùng phía bắc nước Mỹ, mùa xuân thường rất đẹp; còn ở nơi khác thì mùa xuân chẳng khác mấy so với các mùa khác."),
    L(64.0, "When I lived in Oregon, I saw a real spring for the first time. The trees turned green, pink and purple, and the whole landscape looked different. But in the other cities where I've lived, this type of spring season doesn't exist.", "Khi sống ở Oregon, lần đầu tôi thấy một mùa xuân thật sự. Cây chuyển sang xanh, hồng, tím, và cả phong cảnh trông khác hẳn. Nhưng ở những thành phố khác tôi từng sống thì không có kiểu mùa xuân này."),
    L(81.0, "Spring is also the season when the days get longer, because most countries start daylight saving time at the beginning of spring. This is my favorite thing about the season.", "Mùa xuân cũng là lúc ngày dài ra, vì hầu hết các nước bắt đầu giờ mùa hè vào đầu xuân. Đây là điều tôi thích nhất ở mùa này.")
   ],
   "questions": [
    Q("Từ trong ngữ cảnh", "What is another English word for \"fall\"?", ["Spring", "Autumn", "Winter", "Season"], 1, "\"In English, the fall season is also called autumn.\"", [2]),
    Q("Chi tiết", "How is spring universally known?", ["As the coldest season", "As the season that brings life", "As the season for vacations", "As the rainy season"], 1, "\"Spring is universally known as the season that brings life.\" Hoa nở, cây ra lá mới.", [4]),
    Q("Chi tiết", "Where did he see a real spring for the first time?", ["In Mexico", "In Oregon", "In Southern California", "In Europe"], 1, "\"When I lived in Oregon, I saw a real spring for the first time.\"", [7]),
    Q("Chi tiết", "What is his favorite thing about spring?", ["The flowers", "The days get longer", "The rain", "The holidays"], 1, "\"Spring is also the season when the days get longer… This is my favorite thing about the season.\"", [8])
   ]},
  {"title": "Mùa hè, mùa anh thích nhất", "start": 93.0, "end": 148.0,
   "summary": "Mùa hè là mùa anh thích nhất vì yêu nắng và ngày dài. Ở vài thành phố, nhiệt độ có thể lên 40–45 độ, trên 40 độ thì kể cả anh cũng thấy quá nóng. Trẻ con thích mùa hè vì được nghỉ hè: hồi nhỏ, tháng 6 là tháng cuối năm học nên ai cũng háo hức, và được nghỉ khoảng hai tháng rưỡi. Mùa hè cũng là mùa nhiều gia đình đi du lịch.",
   "lines": [
    L(93.0, "Okay, now let's talk about summer. This is my favorite season, because I love the sun and I love long days.", "Giờ hãy nói về mùa hè. Đây là mùa tôi thích nhất, vì tôi yêu nắng và những ngày dài."),
    L(100.5, "Of course, in some places summer can be uncomfortable because of the heat. In certain cities, the temperature in the summer can be 40 or even 45 degrees Celsius.", "Tất nhiên, ở vài nơi mùa hè có thể khó chịu vì nóng. Ở một số thành phố, nhiệt độ mùa hè có thể lên 40, thậm chí 45 độ C."),
    L(111.0, "This is too hot even for me. I can handle hot weather, but if it's hotter than 40 degrees, that's a little too much.", "Như vậy là quá nóng, kể cả với tôi. Tôi chịu được trời nóng, nhưng trên 40 độ thì hơi quá."),
    L(119.0, "Summer is usually kids' favorite season too, because they have summer break, or summer vacation.", "Mùa hè cũng thường là mùa trẻ con thích nhất, vì được nghỉ hè."),
    L(125.5, "When I was young, everyone would get so excited in June, because it was the last month of school. We would get about two and a half months of break, and it was great.", "Hồi nhỏ, ai cũng háo hức vào tháng 6 vì đó là tháng cuối năm học. Chúng tôi được nghỉ khoảng hai tháng rưỡi, rất tuyệt."),
    L(136.5, "Summer is also the season when many people take family vacations and travel. In my opinion, summer is the best season of them all.", "Mùa hè cũng là mùa nhiều người đi nghỉ cùng gia đình và du lịch. Theo tôi, mùa hè là mùa tuyệt nhất.")
   ],
   "questions": [
    Q("Chi tiết", "Why is summer his favorite season?", ["He loves swimming.", "He loves the sun and long days.", "He has a long vacation from work.", "It is never too hot."], 1, "\"This is my favorite season, because I love the sun and I love long days.\"", [0]),
    Q("Chi tiết", "When is the weather too hot for him?", ["Hotter than 30 degrees", "Hotter than 40 degrees", "Hotter than 50 degrees", "It is never too hot for him."], 1, "\"If it's hotter than 40 degrees, that's a little too much.\"", [2]),
    Q("Suy luận", "Why did everyone get so excited in June when he was young?", ["It was his birthday.", "It was the last month of school.", "It started to snow.", "They went to Oregon."], 1, "\"Everyone would get so excited in June, because it was the last month of school.\"", [4]),
    Q("Chi tiết", "How long was their summer break?", ["About two weeks", "About two and a half months", "About six months", "One month"], 1, "\"We would get about two and a half months of break.\"", [4])
   ]},
  {"title": "Mùa thu đổi màu và mùa đông", "start": 148.0, "end": 262.0,
   "summary": "Giống mùa xuân, có nơi không thật sự có mùa thu. Ở Oregon, từ cuối tháng 9 lá chuyển sang đỏ, cam, vàng rồi rụng đầy đường, đi đâu cũng nghe lá giòn dưới chân. Mùa đông với nhiều người là tệ nhất vì lạnh, và ở xứ lạnh nó kéo dài, mang lại nhiều vất vả. Nơi anh sống (Nam California, Mexico) mùa đông ôn hòa, không có tuyết. Mùa đông có tuyết cũng đẹp và có trò trượt tuyết.",
   "lines": [
    L(148.0, "Okay, now let's talk about fall, or autumn. Fall is similar to spring in that some places don't really have this season.", "Giờ nói về mùa thu. Mùa thu giống mùa xuân ở chỗ có nơi không thật sự có mùa này."),
    L(155.5, "But if you go to a region that does have this season, you'll see some amazing colors. For example, when I lived in Oregon, fall was a distinct season.", "Nhưng nếu đến vùng có mùa thu, bạn sẽ thấy những sắc màu tuyệt đẹp. Ví dụ, khi tôi sống ở Oregon, mùa thu rất rõ rệt."),
    L(165.0, "Around the end of September, the leaves on the trees would change color and become red, orange and yellow.", "Khoảng cuối tháng 9, lá cây đổi màu, chuyển sang đỏ, cam và vàng."),
    L(172.5, "If you've never seen this before, I recommend that you take a trip to a region that has this season. It's such a cool experience to see the colors.", "Nếu bạn chưa từng thấy cảnh này, tôi khuyên bạn đi một chuyến đến vùng có mùa thu. Được ngắm những sắc màu ấy thật tuyệt."),
    L(181.0, "And of course, leaves fall down from the trees, so there are leaves everywhere on the ground. That means that when you walk, there are always leaves crunching under your feet. But in most of the cities where I've lived, there is no real fall season.", "Và tất nhiên lá rụng khỏi cây nên khắp mặt đất toàn lá. Đi đâu cũng nghe lá giòn rạo rạo dưới chân. Nhưng ở hầu hết các thành phố tôi từng sống thì không có mùa thu thật sự."),
    L(197.0, "All right, lastly, let's talk about winter. For many people, this is the worst season, because it's really cold.", "Cuối cùng là mùa đông. Với nhiều người đây là mùa tệ nhất vì rất lạnh."),
    L(205.0, "If you live in a cold country, winter lasts for a really long time. This brings a lot of problems and hard work.", "Nếu sống ở xứ lạnh, mùa đông kéo dài rất lâu, mang lại nhiều phiền toái và vất vả."),
    L(213.0, "In the cities where I've lived, though, winter is mild. In Southern California and Mexico, the temperature doesn't get very low, and it doesn't snow. So I've never experienced a true winter before, and I'm okay with that.", "Nhưng ở những thành phố tôi sống, mùa đông ôn hòa. Ở Nam California và Mexico, nhiệt độ không xuống thấp lắm và không có tuyết. Nên tôi chưa từng trải qua một mùa đông thật sự, và tôi thấy vậy cũng được."),
    L(233.0, "I think winter can also be beautiful if there's snow, and there are plenty of fun winter activities that you can only do in the snow, like skiing and snowboarding.", "Tôi nghĩ mùa đông cũng có thể đẹp nếu có tuyết, và có nhiều hoạt động vui chỉ làm được trên tuyết như trượt tuyết bằng ván hay bằng ván đơn."),
    L(244.0, "So winter can be either miserable or great, depending on who you are and where you are.", "Vậy nên mùa đông có thể khổ sở hoặc tuyệt vời, tùy bạn là ai và bạn ở đâu."),
    L(250.5, "Okay, that's all for today. Leave a comment and tell me what your favorite season is. I'll see you next time.", "Hôm nay vậy thôi. Hãy bình luận mùa bạn thích nhất. Hẹn gặp lại.")
   ],
   "questions": [
    Q("Chi tiết", "When did the leaves start to change color in Oregon?", ["In early June", "Around the end of September", "In December", "In March"], 1, "\"Around the end of September, the leaves on the trees would change color.\"", [2]),
    Q("Chi tiết", "What colors did the leaves become?", ["Green, pink and purple", "Red, orange and yellow", "White and gray", "Blue and green"], 1, "\"Become red, orange and yellow.\" Xanh, hồng, tím là màu cây vào mùa xuân ở đoạn 1.", [2]),
    Q("Chi tiết", "What is winter like where he has lived?", ["Very cold with a lot of snow", "Mild — not very cold and no snow", "Long and dark", "Very rainy"], 1, "\"In Southern California and Mexico, the temperature doesn't get very low, and it doesn't snow.\"", [7]),
    Q("Ý chính", "What is his conclusion about winter?", ["Winter is always the worst season.", "It can be miserable or great, depending on who and where you are.", "Everyone loves winter.", "Winter is only good for skiing."], 1, "\"Winter can be either miserable or great, depending on who you are and where you are.\"", [9])
   ]}
 ]})

# ---------------- 7. Dentist ----------------
videos.append({
 "id": "a2-dentist", "youtubeId": "irGnL5nzR0Y", "title": "A2 English Listening Practice — Dentist", "duration": "4:22",
 "summary": {
  "oneLine": "Đi khám răng: cạo cao răng, chảy máu nướu, sâu răng, chỉ nha khoa, niềng răng và chi phí ở Mỹ so với Mexico.",
  "overview": "Người nói không thích đi nha sĩ nhưng thấy chủ đề này quan trọng. Ở Mỹ, người ta khám răng định kỳ 1–3 lần một năm: nha sĩ cạo mảng bám, làm sạch, dùng chỉ nha khoa và kiểm tra sâu răng. Hồi nhỏ anh bị chảy máu nướu và có 3 lỗ sâu; giờ anh đánh răng và dùng chỉ nha khoa hai lần một ngày. Anh niềng răng từ 21 đến 23 tuổi và rất ghét. Ở Mỹ chữa răng rất đắt nếu không có bảo hiểm, còn ở Mexico thì rẻ hơn nhiều.",
  "points": [
   {"text": "Ở Mỹ khám răng định kỳ 1–3 lần/năm; nha sĩ cạo mảng bám (plaque), anh thấy khó chịu nhưng cần thiết.", "seg": 1},
   {"text": "Nướu chảy máu khi không khỏe; hồi nhỏ anh có 3 lỗ sâu; giờ đánh răng và dùng chỉ nha khoa 2 lần/ngày thành thói quen.", "seg": 2},
   {"text": "Niềng răng từ 21 đến 23 tuổi. Ở Mỹ chữa răng đắt nếu không có bảo hiểm; ở Mexico rẻ hơn nhiều.", "seg": 3}
  ],
  "vocab": [
   {"en": "checkup", "vi": "khám định kỳ"}, {"en": "plaque", "vi": "mảng bám, cao răng"},
   {"en": "gums", "vi": "nướu, lợi"}, {"en": "floss", "vi": "dùng chỉ nha khoa"},
   {"en": "cavity", "vi": "lỗ sâu răng"}, {"en": "braces", "vi": "niềng răng"},
   {"en": "orthodontist", "vi": "bác sĩ chỉnh nha"}, {"en": "dental insurance", "vi": "bảo hiểm nha khoa"}
  ]
 },
 "segments": [
  {"title": "Khám răng định kỳ và mảng bám", "start": 0, "end": 79.0,
   "summary": "Anh không thích đi nha sĩ nhưng thấy chủ đề này quan trọng. Ở Mỹ, đi nha sĩ là chuyện bình thường, nhiều người khám định kỳ 1–3 lần mỗi năm. Khi khám, nha sĩ làm sạch răng và kiểm tra vấn đề lớn. Anh ghét lúc họ dùng dụng cụ cạo mảng bám (plaque, thứ hình thành do ăn đồ ngọt), thấy khó chịu nhưng biết là cần thiết.",
   "lines": [
    L(0.0, INTRO + SUB, INTRO_VI + SUB_VI),
    L(17.5, "So today I'm going to talk about dentist appointments. Personally, I don't like this topic at all, because I don't like going to the dentist. But it's a pretty important topic, so why don't we talk about it?", "Hôm nay tôi sẽ nói về những lần đi khám răng. Cá nhân tôi chẳng thích chủ đề này chút nào vì tôi không thích đi nha sĩ. Nhưng đây là chủ đề khá quan trọng, nên mình nói về nó nhé."),
    L(33.0, "In the US, going to the dentist is a normal part of people's lives. Many people go to the dentist once, twice or three times a year for routine checkups.", "Ở Mỹ, đi nha sĩ là chuyện bình thường trong cuộc sống. Nhiều người đi nha sĩ một, hai hoặc ba lần mỗi năm để khám định kỳ."),
    L(45.0, "During a normal checkup, the dentist cleans your teeth and checks to see if you have any major problems.", "Trong một lần khám bình thường, nha sĩ làm sạch răng và kiểm tra xem bạn có vấn đề gì lớn không."),
    L(52.0, "I hate the way that dentists clean teeth, because for me it feels really uncomfortable. First, they use a tool to scrape off all the plaque.", "Tôi ghét cách nha sĩ làm sạch răng vì tôi thấy rất khó chịu. Đầu tiên họ dùng dụng cụ cạo hết mảng bám."),
    L(62.0, "Plaque is the stuff that forms on your teeth from eating things such as sugar. It's not good to have a lot of plaque, so the dentist removes it during your checkup.", "Mảng bám là thứ hình thành trên răng do ăn những thứ như đường. Có nhiều mảng bám không tốt, nên nha sĩ loại bỏ nó khi khám."),
    L(73.0, "I think it's uncomfortable when they do this, but I know it's necessary.", "Tôi thấy khó chịu khi họ làm vậy, nhưng tôi biết là cần thiết.")
   ],
   "questions": [
    Q("Chi tiết", "How often do many people in the US go to the dentist?", ["Once every five years", "Once, twice or three times a year", "Every month", "Only when they have pain"], 1, "\"Many people go to the dentist once, twice or three times a year for routine checkups.\"", [2]),
    Q("Chi tiết", "What does the dentist do during a normal checkup?", ["Gives you braces", "Cleans your teeth and checks for major problems", "Takes out a tooth", "Sells you a toothbrush"], 1, "\"The dentist cleans your teeth and checks to see if you have any major problems.\"", [3]),
    Q("Từ trong ngữ cảnh", "What is \"plaque\"?", ["A kind of toothpaste", "The stuff that forms on your teeth from eating things like sugar", "A dentist's tool", "A type of candy"], 1, "\"Plaque is the stuff that forms on your teeth from eating things such as sugar.\"", [5])
   ]},
  {"title": "Nướu, sâu răng và thói quen dùng chỉ nha khoa", "start": 79.0, "end": 162.0,
   "summary": "Nha sĩ có khi phải cạo mảng bám quanh nướu (phần màu hồng trên và dưới răng); nướu không khỏe sẽ chảy máu, như anh hồi nhỏ. Sau đó họ đánh răng, dùng chỉ nha khoa rồi kiểm tra sâu răng. Trẻ con hay sâu răng vì ăn nhiều đường và đánh răng không kỹ; anh từng có 3 lỗ sâu. Giờ anh đánh răng và dùng chỉ nha khoa hai lần mỗi ngày. Ở Mỹ nhiều người không dùng chỉ nha khoa; hồi nhỏ anh cũng ít dùng, nhưng giờ đã thành thói quen.",
   "lines": [
    L(79.0, "Sometimes the dentist needs to remove plaque from around your gums. Your gums are the pink parts above and below your teeth.", "Đôi khi nha sĩ phải cạo mảng bám quanh nướu. Nướu là phần màu hồng ở trên và dưới răng."),
    L(87.0, "If your gums are unhealthy, they can bleed when the dentist cleans your mouth. When I was younger, my gums would always bleed during my dentist appointments.", "Nếu nướu không khỏe, chúng có thể chảy máu khi nha sĩ làm sạch. Hồi nhỏ, lần nào đi nha sĩ nướu tôi cũng chảy máu."),
    L(101.0, "So after the dentist removes your plaque, they usually brush and floss your teeth. Then they check for cavities.", "Sau khi cạo mảng bám, nha sĩ thường chải răng và dùng chỉ nha khoa cho bạn, rồi kiểm tra sâu răng."),
    L(108.5, "If you don't take good care of your teeth, it's easy to develop cavities. Children often get a lot of cavities, because they eat a lot of sugar and they don't clean their teeth well.", "Nếu không chăm sóc răng tốt thì rất dễ sâu răng. Trẻ con thường bị sâu răng nhiều vì ăn nhiều đường và không vệ sinh răng kỹ."),
    L(120.0, "I had three cavities when I was younger, but now I take better care of my teeth. I hope I don't get any more cavities in the future.", "Hồi nhỏ tôi có ba lỗ sâu, nhưng giờ tôi chăm sóc răng tốt hơn. Mong là sau này không bị sâu nữa."),
    L(130.0, "Nowadays I usually brush my teeth twice a day, and I floss twice a day too.", "Bây giờ tôi thường đánh răng hai lần một ngày và dùng chỉ nha khoa hai lần một ngày."),
    L(137.5, "In the US, it's normal for people to brush their teeth in the morning and at night, but many people don't floss.", "Ở Mỹ, người ta thường đánh răng buổi sáng và buổi tối, nhưng nhiều người không dùng chỉ nha khoa."),
    L(146.0, "I rarely flossed when I was younger, and it was the same for most of my friends. But now it feels really weird if I don't floss, because I've developed the habit. How about you? How often do you brush and floss your teeth?", "Hồi nhỏ tôi hiếm khi dùng chỉ nha khoa, bạn bè tôi cũng vậy. Nhưng giờ không dùng thì thấy rất lạ, vì đã thành thói quen. Còn bạn? Bạn đánh răng và dùng chỉ nha khoa bao lâu một lần?")
   ],
   "questions": [
    Q("Từ trong ngữ cảnh", "What are \"gums\"?", ["Something you chew", "The pink parts above and below your teeth", "Small holes in your teeth", "Metal on your teeth"], 1, "\"Your gums are the pink parts above and below your teeth.\"", [0]),
    Q("Suy luận", "Why do children often get a lot of cavities?", ["They go to the dentist too often.", "They eat a lot of sugar and don't clean their teeth well.", "They floss too much.", "They have braces."], 1, "\"Because they eat a lot of sugar and they don't clean their teeth well.\"", [3]),
    Q("Chi tiết", "How many cavities did he have when he was younger?", ["None", "Three", "Five", "Ten"], 1, "\"I had three cavities when I was younger.\"", [4]),
    Q("Chi tiết", "Why does it feel weird now if he doesn't floss?", ["His dentist told him to.", "He has developed the habit.", "His gums bleed.", "He has braces."], 1, "\"Now it feels really weird if I don't floss, because I've developed the habit.\"", [7])
   ]},
  {"title": "Niềng răng và chi phí nha khoa", "start": 162.0, "end": 255.0,
   "summary": "Người ta cũng đến nha sĩ hoặc bác sĩ chỉnh nha để niềng răng. Anh niềng từ 21 đến 23 tuổi và rất ghét: trông xấu, khó vệ sinh, nhất là dùng chỉ nha khoa. Ở Mỹ, nhiều người có bảo hiểm nha khoa trả phần lớn chi phí, không có bảo hiểm thì rất đắt. Ở Mexico rẻ và dễ hơn nhiều, có lẽ không cần bảo hiểm. Nhìn chung chăm sóc răng ở Mỹ đắt hơn nhiều.",
   "lines": [
    L(162.0, "So, another reason why people go to the dentist or orthodontist is for braces. I got braces when I was 21, and I had them until I was 23.", "Một lý do khác để đi nha sĩ hoặc bác sĩ chỉnh nha là niềng răng. Tôi niềng răng năm 21 tuổi và đeo đến năm 23 tuổi."),
    L(174.0, "I really hated having braces. They looked horrible, and they made it really hard to clean my teeth. I remember how much I hated flossing when I had braces. I'm glad I don't have them anymore.", "Tôi rất ghét đeo niềng. Trông thật xấu, và rất khó vệ sinh răng. Tôi nhớ mình ghét dùng chỉ nha khoa lúc đeo niềng đến mức nào. Mừng là giờ không còn đeo nữa."),
    L(187.0, "Lastly, let's talk about the price of going to the dentist or orthodontist. In the US, many people have dental insurance, which covers most of the cost. But if you don't have insurance, it can be really expensive.", "Cuối cùng, hãy nói về chi phí đi nha sĩ hay chỉnh nha. Ở Mỹ, nhiều người có bảo hiểm nha khoa chi trả phần lớn chi phí. Nhưng không có bảo hiểm thì có thể rất đắt."),
    L(202.0, "In other countries it's much cheaper. For example, in Mexico it's cheap and easy to see a dentist or get braces. You probably don't need insurance, because the price usually isn't that high.", "Ở các nước khác rẻ hơn nhiều. Ví dụ ở Mexico, đi nha sĩ hay niềng răng vừa rẻ vừa dễ. Có lẽ bạn chẳng cần bảo hiểm vì giá thường không cao."),
    L(215.5, "But of course, some procedures are more expensive than others, and it could be a lot of money if you need a lot of work done on your mouth. But overall, dental care is much more expensive in the US.", "Tất nhiên một số thủ thuật đắt hơn, và có thể tốn nhiều tiền nếu cần chữa nhiều. Nhưng nhìn chung chăm sóc răng ở Mỹ đắt hơn nhiều."),
    L(233.0, "All right, that's all for today. Leave a comment and tell me if you go to the dentist regularly, and remember to subscribe to the channel, click on the bell and follow us on Instagram for more English tips and lessons. I'll see you next time.", "Hôm nay vậy thôi. Hãy bình luận cho tôi biết bạn có đi nha sĩ đều đặn không, và nhớ đăng ký kênh, bấm chuông, theo dõi trên Instagram. Hẹn gặp lại.")
   ],
   "questions": [
    Q("Chi tiết", "How long did he have braces?", ["From age 12 to 14", "From age 21 to 23", "From age 18 to 21", "For six months"], 1, "\"I got braces when I was 21, and I had them until I was 23.\"", [0]),
    Q("Chi tiết", "Why did he hate having braces?", ["They were too expensive.", "They looked horrible and made it hard to clean his teeth.", "They hurt every day.", "His friends laughed at him."], 1, "\"They looked horrible, and they made it really hard to clean my teeth.\"", [1]),
    Q("Chi tiết", "In the US, what covers most of the cost of the dentist?", ["The government", "Dental insurance", "The dentist", "Your school"], 1, "\"Many people have dental insurance, which covers most of the cost.\"", [2]),
    Q("Ý chính", "How does dental care in Mexico compare to the US?", ["It is more expensive in Mexico.", "It is cheaper and easier in Mexico.", "It is the same.", "You can't get braces in Mexico."], 1, "\"In Mexico it's cheap and easy to see a dentist or get braces… Overall, dental care is much more expensive in the US.\"", [3, 4])
   ]}
 ]})

# ---------------- 8. Happiness ----------------
videos.append({
 "id": "a2-happiness", "youtubeId": "hILfe20PsXk", "title": "A2 English Listening Practice — Happiness", "duration": "4:17",
 "summary": {
  "oneLine": "Hạnh phúc đến từ đâu: các mối quan hệ, công việc, sở thích, du lịch — và việc tự chọn để hạnh phúc.",
  "overview": "Mỗi người nghĩ khác nhau về hạnh phúc: phải đi tìm, đến từ những thứ mình yêu, hay đến từ bên trong. Theo người nói, hạnh phúc chịu ảnh hưởng của cả yếu tố bên trong lẫn bên ngoài: ta có thể chọn hạnh phúc, nhưng hoàn cảnh làm việc đó dễ hay khó hơn. Những thứ giúp ta hạnh phúc: quan hệ tốt với gia đình, bạn bè; công việc mình đam mê; sở thích; du lịch ra khỏi vùng an toàn. Cuối cùng, dù gặp chuyện tiêu cực, ta vẫn có thể chọn nhìn mặt tích cực hoặc bỏ qua và bước tiếp.",
  "points": [
   {"text": "Người ta nghĩ khác nhau về hạnh phúc. Với anh, hạnh phúc chịu ảnh hưởng cả bên trong lẫn bên ngoài; ta có thể chọn hạnh phúc.", "seg": 1},
   {"text": "Quan hệ tốt với gia đình, bạn bè mang lại niềm vui; nên tìm công việc mình thích, ít nhất là không khổ sở.", "seg": 2},
   {"text": "Sở thích và du lịch giúp ta vui hơn; gặp chuyện xấu, ta vẫn có thể chọn hạnh phúc.", "seg": 3}
  ],
  "vocab": [
   {"en": "happiness", "vi": "hạnh phúc"}, {"en": "internal / external", "vi": "bên trong / bên ngoài"},
   {"en": "relationship", "vi": "mối quan hệ"}, {"en": "passionate", "vi": "đam mê"},
   {"en": "dread", "vi": "sợ, ngại (điều sắp đến)"}, {"en": "miserable", "vi": "khổ sở"},
   {"en": "comfort zone", "vi": "vùng an toàn"}, {"en": "frustrating", "vi": "gây bực bội"}
  ]
 },
 "segments": [
  {"title": "Hạnh phúc là gì?", "start": 0, "end": 70.5,
   "summary": "Ai cũng muốn hạnh phúc nên ai cũng quan tâm chủ đề này. Có người nghĩ phải đi tìm hạnh phúc, có người nghĩ có thể luôn hạnh phúc; có người cho rằng hạnh phúc đến từ những thứ, hoạt động và con người mình yêu, có người cho rằng nó đến từ bên trong. Với người nói, hạnh phúc chịu ảnh hưởng cả yếu tố bên trong và bên ngoài: ta có thể chọn hạnh phúc, nhưng mọi thứ xung quanh làm lựa chọn đó dễ hơn hoặc khó hơn.",
   "lines": [
    L(0.0, INTRO, INTRO_VI),
    L(7.5, "Before we start, remember to download the Listening Time podcast and become a member at patreon.com/listeningtime to receive my listening practice seminars, extra podcast episodes and sound training videos.", "Trước khi bắt đầu, nhớ tải podcast Listening Time và đăng ký thành viên tại patreon.com/listeningtime để nhận các buổi luyện nghe, tập podcast thêm và video luyện âm."),
    L(23.0, "Okay, today we're going to talk about happiness. This is a topic that we all love and care about, because everyone wants to be happy.", "Hôm nay chúng ta sẽ nói về hạnh phúc. Đây là chủ đề ai cũng yêu thích và quan tâm, vì ai cũng muốn hạnh phúc."),
    L(32.5, "First, let's talk about what happiness is. Some people think that they need to find happiness. Other people think that they can be happy all the time.", "Trước hết, hạnh phúc là gì? Có người nghĩ họ phải đi tìm hạnh phúc. Có người nghĩ họ có thể hạnh phúc mọi lúc."),
    L(41.0, "Some people feel that happiness comes from the things, activities and people that they love. Other people think that happiness comes from within us. People have many different opinions about happiness.", "Có người cảm thấy hạnh phúc đến từ những đồ vật, hoạt động và con người họ yêu quý. Người khác lại nghĩ hạnh phúc đến từ bên trong mỗi người. Mọi người có rất nhiều quan điểm khác nhau về hạnh phúc."),
    L(57.0, "For me, happiness is influenced by internal and external factors. I think that we can choose to be happy, but the things around us can make it easier or harder to make this choice.", "Với tôi, hạnh phúc chịu ảnh hưởng của cả yếu tố bên trong và bên ngoài. Tôi nghĩ ta có thể chọn để hạnh phúc, nhưng những thứ xung quanh có thể làm lựa chọn đó dễ hơn hoặc khó hơn.")
   ],
   "questions": [
    Q("Chi tiết", "Why does everyone care about this topic?", ["Because it is easy", "Because everyone wants to be happy", "Because it is on the news", "Because it is about money"], 1, "\"This is a topic that we all love and care about, because everyone wants to be happy.\"", [2]),
    Q("Từ trong ngữ cảnh", "\"Happiness comes from within us\" means happiness comes from…", ["other people", "inside ourselves", "money and things", "the weather"], 1, "\"From within us\" = từ bên trong chính mình, đối lập với \"things, activities and people that they love\".", [4]),
    Q("Ý chính", "What is the speaker's own opinion about happiness?", ["It only comes from money.", "It is influenced by internal and external factors; we can choose it, but things around us make it easier or harder.", "Nobody can be happy all the time, so don't try.", "It only comes from other people."], 1, "\"Happiness is influenced by internal and external factors. I think that we can choose to be happy, but the things around us can make it easier or harder.\"", [5])
   ]},
  {"title": "Các mối quan hệ và công việc", "start": 70.5, "end": 147.5,
   "summary": "Quan hệ tốt với gia đình giúp cuộc sống tốt hơn, còn mâu thuẫn trong gia đình gây nhiều căng thẳng. Bạn bè cũng vậy: có bạn đáng tin, quan tâm mình thì vui; không có bạn tốt thì buồn. Có người độc lập không cần nhiều bạn, có người vui hơn khi đông bạn. Công việc mình đam mê mang lại sự hài lòng, nhưng nhiều người ngại đi làm sáng thứ Hai và chỉ mong cuối tuần. Nên tìm một nghề mình thích; không cần yêu nó, nhưng đừng khổ sở.",
   "lines": [
    L(70.5, "Let's talk about some of the things that might make us happy. Of course, having good relationships can make us happy.", "Hãy nói về những thứ có thể khiến ta hạnh phúc. Tất nhiên, có những mối quan hệ tốt khiến ta hạnh phúc."),
    L(77.0, "If you have good relationships with your family members, life is better. However, if you have problems with your family, or fights with your family members, this can cause a lot of stress.", "Nếu bạn có quan hệ tốt với người trong gia đình, cuộc sống tốt đẹp hơn. Nhưng nếu có vấn đề hay cãi nhau với gia đình, điều đó gây rất nhiều căng thẳng."),
    L(88.5, "The same thing applies to friendships. If we have friends who we can trust and who care about us, this gives us joy.", "Tình bạn cũng vậy. Nếu có những người bạn mình tin tưởng và quan tâm mình, ta thấy vui."),
    L(97.0, "But on the other hand, if you don't have good friends, or if you have problems with your friends, this can make you unhappy.", "Ngược lại, nếu không có bạn tốt hoặc có vấn đề với bạn bè, bạn có thể thấy không vui."),
    L(103.5, "Some people are more independent and they don't need many friends, but other people are happier with many friends.", "Có người độc lập hơn và không cần nhiều bạn, nhưng có người lại vui hơn khi có nhiều bạn."),
    L(112.0, "Another thing that sometimes makes people happy is their work. If you're passionate about your job, then working can make you feel satisfied.", "Một thứ khác đôi khi khiến người ta hạnh phúc là công việc. Nếu bạn đam mê công việc, đi làm sẽ khiến bạn thấy hài lòng."),
    L(120.0, "But many people have jobs that they don't like. They dread going to work on Monday mornings, and they're always looking forward to the weekend.", "Nhưng nhiều người làm công việc họ không thích. Họ ngại đi làm mỗi sáng thứ Hai và lúc nào cũng mong đến cuối tuần."),
    L(132.5, "So these people might be unhappy on weekdays and happy on weekends. This isn't the ideal situation.", "Nên những người này có thể buồn vào ngày thường và vui vào cuối tuần. Đó không phải tình huống lý tưởng."),
    L(139.5, "It's important to find a career that you enjoy. You don't have to love it, but you shouldn't be miserable either.", "Điều quan trọng là tìm một nghề mình thích. Bạn không cần phải yêu nó, nhưng cũng không nên thấy khổ sở.")
   ],
   "questions": [
    Q("Chi tiết", "What can problems or fights with your family cause?", ["More free time", "A lot of stress", "Better relationships", "More friends"], 1, "\"If you have problems with your family or fights with your family members, this can cause a lot of stress.\"", [1]),
    Q("Chi tiết", "What kind of friends give us joy?", ["Friends who live far away", "Friends we can trust and who care about us", "Friends who are rich", "Friends from work"], 1, "\"If we have friends who we can trust and who care about us, this gives us joy.\"", [2]),
    Q("Từ trong ngữ cảnh", "\"They dread going to work on Monday mornings\" means they…", ["love Monday mornings", "really don't want to go and feel bad about it", "work only on Mondays", "are always late on Mondays"], 1, "\"Dread\" = sợ, ngại điều sắp đến. Câu sau: họ luôn mong đến cuối tuần.", [6]),
    Q("Ý chính", "What is his advice about careers?", ["You must love your job.", "Find a career you enjoy — you don't have to love it, but you shouldn't be miserable.", "Only work on weekends.", "Money is more important than happiness."], 1, "\"It's important to find a career that you enjoy. You don't have to love it, but you shouldn't be miserable either.\"", [8])
   ]},
  {"title": "Sở thích, du lịch và chọn để hạnh phúc", "start": 147.5, "end": 245.0,
   "summary": "Sở thích giúp ta vui trong thời gian rảnh; anh luôn thấy hạnh phúc hơn khi dành thời gian trong tuần cho sở thích. Du lịch giúp ta ra khỏi vùng an toàn, khám phá điều mới và biết trân trọng thế giới. Cuối cùng, ta có thể chọn hạnh phúc dù mọi thứ chưa hoàn hảo: khi gặp chuyện tiêu cực, hãy tìm điểm tích cực hoặc bỏ qua và bước tiếp. Không dễ, nhưng ta có thể chọn hạnh phúc trong nhiều tình huống.",
   "lines": [
    L(147.5, "All right, another thing that makes people happy is having hobbies. When you find activities that you like, you can have a lot of fun in your free time.", "Một điều khác khiến người ta hạnh phúc là có sở thích. Khi tìm được hoạt động mình thích, bạn sẽ có nhiều niềm vui trong thời gian rảnh."),
    L(156.0, "I always feel happier when I dedicate some time during the week to my hobbies. There are so many different hobbies to choose from, so I think everyone can find one.", "Tôi luôn thấy vui hơn khi dành chút thời gian trong tuần cho sở thích. Có rất nhiều sở thích để chọn, nên tôi nghĩ ai cũng tìm được một cái."),
    L(167.5, "One more thing that can make people happy is traveling. When you leave your comfort zone and discover new things, places and people, it helps you appreciate the world. I think most people experience positive feelings when they go to new places.", "Một thứ nữa có thể khiến ta hạnh phúc là du lịch. Khi bạn rời vùng an toàn và khám phá những điều, nơi chốn và con người mới, bạn biết trân trọng thế giới hơn. Tôi nghĩ hầu hết mọi người đều có cảm xúc tích cực khi đến nơi mới."),
    L(182.5, "Lastly, let's talk about choosing to be happy. I mentioned that I think there are things that make it easier to be happy, but we can choose to be happy even if things aren't perfect.", "Cuối cùng, hãy nói về việc chọn để hạnh phúc. Tôi đã nói có những thứ giúp ta dễ hạnh phúc hơn, nhưng ta có thể chọn hạnh phúc dù mọi thứ chưa hoàn hảo."),
    L(194.0, "If something negative happens to you, you don't need to automatically feel unhappy. You can find the positive in the situation, or sometimes you can ignore it and move on.", "Nếu có chuyện tiêu cực xảy ra, bạn không nhất thiết phải thấy buồn ngay. Bạn có thể tìm điểm tích cực trong tình huống, hoặc đôi khi bỏ qua và bước tiếp."),
    L(206.0, "There are many negative, frustrating and inconvenient things in life. However, these things don't always need to affect our happiness. It's not easy, but I think we can choose to be happy in many of these situations.", "Cuộc sống có nhiều điều tiêu cực, bực bội và bất tiện. Nhưng chúng không nhất thiết lúc nào cũng ảnh hưởng đến hạnh phúc của ta. Không dễ, nhưng tôi nghĩ ta có thể chọn hạnh phúc trong nhiều tình huống như vậy."),
    L(222.0, OUTRO_POD, OUTRO_POD_VI)
   ],
   "questions": [
    Q("Chi tiết", "When does he always feel happier?", ["When he works on weekends", "When he dedicates some time during the week to his hobbies", "When he buys new things", "When he stays at home"], 1, "\"I always feel happier when I dedicate some time during the week to my hobbies.\"", [1]),
    Q("Từ trong ngữ cảnh", "\"Leave your comfort zone\" means…", ["go home to rest", "do new, unfamiliar things", "leave your job", "sleep more"], 1, "\"Comfort zone\" = vùng an toàn, những gì quen thuộc. Rời khỏi nó tức là thử điều mới, như khám phá nơi chốn và con người mới.", [2]),
    Q("Chi tiết", "What can you do when something negative happens?", ["Always feel unhappy", "Find the positive, or ignore it and move on", "Tell everyone about it", "Stay at home"], 1, "\"You can find the positive in the situation, or sometimes you can ignore it and move on.\"", [4]),
    Q("Ý chính", "What is his final message?", ["Happiness only comes from traveling.", "Even when things aren't perfect, we can often choose to be happy.", "Negative things always ruin our happiness.", "Only lucky people are happy."], 1, "\"We can choose to be happy even if things aren't perfect… It's not easy, but I think we can choose to be happy in many of these situations.\"", [3, 5])
   ]}
 ]})

# ---------------- 9. Coffee ----------------
videos.append({
 "id": "a2-coffee", "youtubeId": "Hi8Z1aQT3Lw", "title": "A2 English Listening Practice — Coffee", "duration": "4:30",
 "summary": {
  "oneLine": "Quan hệ của anh với cà phê, cà phê cốc lớn kiểu Mỹ và espresso kiểu châu Âu, và quán cà phê như nơi làm việc, thư giãn.",
  "overview": "Người nói không uống cà phê mỗi ngày và không cần nó để tỉnh táo; uống nhiều caffeine còn khiến anh bồn chồn. Nhưng anh thích đồ uống nóng nên vẫn hay gọi cà phê khi ăn sáng. Ở Mỹ, người ta uống cả cốc lớn, thêm kem và đường (bố mẹ anh thích vị vani, hạt phỉ), còn ở nhiều nước châu Âu phổ biến hơn là espresso: cốc nhỏ, đậm. Anh thích uống cốc lớn để nhâm nhi. Quán cà phê không chỉ để uống: người ta làm việc, gặp bạn, đọc sách, thư giãn; anh thích làm việc ở quán vì có cảm hứng hơn.",
  "points": [
   {"text": "Anh không cần cà phê, uống nhiều caffeine thì bồn chồn, nhưng thích đồ uống nóng nên vẫn hay uống.", "seg": 1},
   {"text": "Mỹ: cốc lớn, thêm kem và đường. Châu Âu: espresso nhỏ và đậm. Anh thích cốc lớn để nhâm nhi.", "seg": 2},
   {"text": "Quán cà phê để làm việc, gặp bạn, đọc sách, thư giãn; anh làm việc ở quán thấy có cảm hứng hơn.", "seg": 3}
  ],
  "vocab": [
   {"en": "caffeine", "vi": "caffeine (chất trong cà phê)"}, {"en": "anxious", "vi": "lo lắng, bồn chồn"},
   {"en": "beverage", "vi": "đồ uống"}, {"en": "dependent on", "vi": "phụ thuộc vào"},
   {"en": "creamer", "vi": "kem pha cà phê"}, {"en": "espresso shot", "vi": "một ly espresso nhỏ"},
   {"en": "savor", "vi": "nhâm nhi, thưởng thức"}, {"en": "to go", "vi": "mang đi"}
  ]
 },
 "segments": [
  {"title": "Tôi và cà phê", "start": 0, "end": 104.0,
   "summary": "Anh không uống cà phê mỗi ngày và không cần nó để tỉnh táo hay làm việc hiệu quả; uống nhiều caffeine còn khiến anh bồn chồn, mệt cả ngày. Nhưng anh rất thích đồ uống nóng (cà phê, trà, sô-cô-la nóng, nước táo nóng), nên vẫn thích uống cà phê: hay gọi khi ăn sáng ở nhà hàng, đôi khi uống ở nhà. Anh biết nhiều người phụ thuộc vào cà phê, không thể bắt đầu ngày mới nếu thiếu nó.",
   "lines": [
    L(0.0, INTRO, INTRO_VI),
    L(7.5, "Before we start, remember to download the Listening Time podcast. And if you want my specialized training to help you improve your listening, then become a member at patreon.com/listeningtime.", "Trước khi bắt đầu, nhớ tải podcast Listening Time. Nếu muốn bài luyện chuyên sâu giúp cải thiện khả năng nghe, hãy đăng ký thành viên tại patreon.com/listeningtime."),
    L(30.0, "Remember, you'll get my advanced podcast, which will help you reach an advanced level of listening.", "Nhớ là bạn sẽ nhận được podcast nâng cao, giúp bạn đạt trình độ nghe cao cấp."),
    L(35.5, "Okay, today we're going to talk about coffee. For some of you, this might be a really important topic — that depends on how much you like this drink.", "Hôm nay chúng ta sẽ nói về cà phê. Với một số bạn, đây có thể là chủ đề rất quan trọng, tùy bạn thích thức uống này đến mức nào."),
    L(45.0, "Let me first talk about my relationship with coffee. I'm not an everyday coffee drinker, and I don't need coffee to feel awake or productive.", "Trước hết, tôi sẽ nói về \"mối quan hệ\" của tôi với cà phê. Tôi không uống cà phê hằng ngày, và không cần cà phê để tỉnh táo hay làm việc hiệu quả."),
    L(55.5, "In fact, sometimes caffeine can be hard for my body to handle. If I drink too much of it, I might feel anxious or just bad throughout the rest of the day. So as you can see, I don't need coffee in my life.", "Thật ra đôi khi cơ thể tôi khó chịu với caffeine. Uống nhiều quá, tôi có thể thấy bồn chồn hoặc mệt suốt phần còn lại của ngày. Nên như bạn thấy, tôi không cần cà phê trong cuộc sống."),
    L(71.5, "However, on the other hand, I really like warm beverages. It doesn't matter if it's coffee, tea, hot chocolate, apple cider or any other hot drink — I've always loved these types of drinks.", "Tuy nhiên, tôi rất thích đồ uống nóng. Cà phê, trà, sô-cô-la nóng, nước táo nóng hay đồ uống nóng nào cũng được, tôi luôn thích những thứ này."),
    L(84.0, "So even though I don't need coffee, I actually do like drinking it. I often order coffee when I eat breakfast at restaurants, and I even drink it at home sometimes.", "Nên dù không cần cà phê, tôi vẫn thích uống. Tôi hay gọi cà phê khi ăn sáng ở nhà hàng, và đôi khi còn uống ở nhà."),
    L(94.5, "But I know many people who are dependent on coffee, and who couldn't imagine starting their day without it.", "Nhưng tôi biết nhiều người phụ thuộc vào cà phê, không thể tưởng tượng bắt đầu ngày mới mà thiếu nó.")
   ],
   "questions": [
    Q("Chi tiết", "Is he an everyday coffee drinker?", ["Yes, he drinks it every morning.", "No, and he doesn't need coffee to feel awake.", "Yes, he drinks five cups a day.", "No, he never drinks coffee."], 1, "\"I'm not an everyday coffee drinker, and I don't need coffee to feel awake or productive.\" Anh vẫn uống, chỉ là không hằng ngày.", [4]),
    Q("Chi tiết", "How might he feel if he drinks too much caffeine?", ["Very happy", "Anxious or just bad for the rest of the day", "Sleepy", "Hungry"], 1, "\"If I drink too much of it, I might feel anxious or just bad throughout the rest of the day.\"", [5]),
    Q("Suy luận", "Why does he still like drinking coffee?", ["He needs it to work.", "He really likes warm beverages.", "His doctor told him to.", "It is cheap."], 1, "\"I really like warm beverages… So even though I don't need coffee, I actually do like drinking it.\"", [6, 7]),
    Q("Từ trong ngữ cảnh", "People who are \"dependent on coffee\"…", ["never drink coffee", "need coffee and can't start their day without it", "sell coffee", "only drink coffee at night"], 1, "\"Dependent on\" = phụ thuộc vào. Câu giải thích: \"couldn't imagine starting their day without it\".", [8])
   ]},
  {"title": "Cà phê kiểu Mỹ và espresso kiểu châu Âu", "start": 104.0, "end": 183.0,
   "summary": "Ở Mỹ, người ta thường uống cả cốc lớn, thêm kem pha cà phê hoặc đường. Bố mẹ anh luôn có kem nhiều vị như vani, hạt phỉ, cho thật nhiều đến khi ngọt, và hay rót thêm cốc thứ hai buổi sáng. Ở nhiều nước châu Âu, phổ biến hơn là espresso: ly nhỏ, đậm đặc, vị mạnh hơn. Anh mới uống espresso một hai lần, và thích cốc lớn hơn vì muốn nhâm nhi lâu.",
   "lines": [
    L(104.0, "Okay, let's talk about the differences between coffee in different parts of the world.", "Hãy nói về sự khác nhau của cà phê ở các nơi trên thế giới."),
    L(108.0, "In the US, it's really common for people to drink a full cup of coffee. They fill up their mug and add sweeteners like coffee creamer or sugar.", "Ở Mỹ, người ta rất hay uống cả một cốc cà phê đầy. Họ rót đầy cốc và thêm chất tạo ngọt như kem pha cà phê hoặc đường."),
    L(119.0, "I remember that my parents always had different flavors of coffee creamer, like vanilla or hazelnut, and they would add a lot of this until their coffee was sweet. And oftentimes they would refill their mug and drink a second cup of coffee in the morning.", "Tôi nhớ bố mẹ tôi lúc nào cũng có kem pha cà phê nhiều vị như vani hay hạt phỉ, và họ cho thật nhiều đến khi cà phê ngọt. Họ còn hay rót thêm và uống cốc thứ hai vào buổi sáng."),
    L(136.0, "However, I know that in many European countries, this isn't normal. In some of these countries, it's more common to drink espresso shots.", "Nhưng tôi biết ở nhiều nước châu Âu thì không như vậy. Ở vài nước, người ta hay uống espresso hơn."),
    L(145.5, "These shots are really small compared to the coffee that many Americans drink. They're usually more concentrated too, so the flavor is much stronger.", "Những ly này rất nhỏ so với cà phê nhiều người Mỹ uống. Chúng cũng thường đậm đặc hơn nên vị mạnh hơn nhiều."),
    L(155.0, "Honestly, I've only had one or two espresso shots in my whole life, so I don't have much experience with this.", "Thật ra cả đời tôi mới uống espresso một hai lần, nên không có nhiều kinh nghiệm."),
    L(161.0, "I prefer drinking full cups of coffee, because I like to savor the drink. This means that I like to drink it slowly and enjoy it for a longer period of time.", "Tôi thích uống cả cốc lớn hơn, vì tôi thích nhâm nhi. Nghĩa là tôi thích uống chậm và thưởng thức lâu hơn."),
    L(172.0, "How about you? Do you prefer drinking full cups of coffee, or do you like small espresso shots?", "Còn bạn? Bạn thích uống cả cốc cà phê hay những ly espresso nhỏ?")
   ],
   "questions": [
    Q("Chi tiết", "What do Americans usually add to their coffee?", ["Salt", "Sweeteners like coffee creamer or sugar", "Milk only", "Nothing"], 1, "\"They fill up their mug and add sweeteners like coffee creamer or sugar.\"", [1]),
    Q("Chi tiết", "Which creamer flavors did his parents have?", ["Chocolate and mint", "Vanilla and hazelnut", "Caramel and banana", "Strawberry"], 1, "\"Different flavors of coffee creamer, like vanilla or hazelnut.\"", [2]),
    Q("Chi tiết", "How are espresso shots different from American coffee?", ["They are bigger and sweeter.", "They are much smaller and more concentrated, with a stronger flavor.", "They are always cold.", "They have no caffeine."], 1, "\"These shots are really small… They're usually more concentrated too, so the flavor is much stronger.\"", [4]),
    Q("Từ trong ngữ cảnh", "\"I like to savor the drink\" means he likes to…", ["drink it very quickly", "drink it slowly and enjoy it for a long time", "make it himself", "share it with friends"], 1, "Anh giải thích ngay sau: \"This means that I like to drink it slowly and enjoy it for a longer period of time.\"", [6])
   ]},
  {"title": "Quán cà phê", "start": 183.0, "end": 262.0,
   "summary": "Ở nhiều nước, quán cà phê không chỉ để uống cà phê. Có người mua mang đi, nhưng nhiều người ngồi quán để làm việc, gặp bạn, đọc sách hay thư giãn; quán thường có Wi-Fi tốt, nhạc hay, ghế thoải mái. Anh thích làm việc ở quán vì đổi không khí so với ở nhà, thấy có cảm hứng hơn khi có người xung quanh. Nơi anh sống, mọi người hay mang laptop đến quán làm việc.",
   "lines": [
    L(183.0, "Okay, let's talk a little bit about cafes. In many countries, cafes are for more than just coffee.", "Hãy nói một chút về quán cà phê. Ở nhiều nước, quán cà phê không chỉ để uống cà phê."),
    L(189.0, "Sure, there are many people that just order their coffee to go, but a lot of people spend time at coffee shops to work, hang out with friends, read or just relax.", "Tất nhiên nhiều người chỉ mua cà phê mang đi, nhưng nhiều người ngồi ở quán để làm việc, gặp bạn bè, đọc sách hay chỉ thư giãn."),
    L(200.0, "A lot of cafes have good Wi-Fi, nice music and comfortable seating.", "Nhiều quán có Wi-Fi tốt, nhạc hay và chỗ ngồi thoải mái."),
    L(206.0, "Personally, I love working at cafes. It's a nice change from working here at my house. I feel a lot more inspired when I'm in a different environment and when I see other people around me.", "Cá nhân tôi rất thích làm việc ở quán cà phê. Đó là sự thay đổi dễ chịu so với làm ở nhà. Tôi thấy có cảm hứng hơn nhiều khi ở môi trường khác và thấy người khác xung quanh."),
    L(218.0, "Where I live, it's common for people to bring their laptop to the cafe and work while they're drinking their coffee. And I think that coffee shops are also comfortable places to just relax and enjoy a nice drink.", "Nơi tôi sống, mọi người hay mang laptop đến quán và làm việc trong lúc uống cà phê. Tôi nghĩ quán cà phê cũng là nơi dễ chịu để thư giãn và thưởng thức đồ uống ngon."),
    L(232.0, OUTRO_POD, OUTRO_POD_VI)
   ],
   "questions": [
    Q("Chi tiết", "Besides drinking coffee, what do people do at coffee shops?", ["Sleep and cook", "Work, hang out with friends, read or relax", "Buy groceries", "Watch movies"], 1, "\"A lot of people spend time at coffee shops to work, hang out with friends, read or just relax.\"", [1]),
    Q("Chi tiết", "What do a lot of cafes have?", ["Free food", "Good Wi-Fi, nice music and comfortable seating", "A swimming pool", "Loud TVs"], 1, "\"A lot of cafes have good Wi-Fi, nice music and comfortable seating.\"", [2]),
    Q("Suy luận", "Why does he love working at cafes?", ["The coffee is free.", "It's a change from home, and he feels more inspired around other people.", "His house has no internet.", "His boss works there."], 1, "\"It's a nice change from working here at my house. I feel a lot more inspired when I'm in a different environment.\"", [3]),
    Q("Từ trong ngữ cảnh", "\"Order their coffee to go\" means…", ["drink it at the cafe", "buy it and take it away", "order it online", "order a very big coffee"], 1, "\"To go\" = mang đi, trái với ngồi lại quán.", [1])
   ]}
 ]})

# ---------------- 10. Names ----------------
videos.append({
 "id": "a2-names", "youtubeId": "_Y4NVXuPAfc", "title": "A2 English Listening Practice — Names", "duration": "4:19",
 "summary": {
  "oneLine": "Cách đặt tên ở Mỹ và Mexico, và biệt danh (Robert là Bob, William là Bill).",
  "overview": "Người Mỹ thường có ba tên: tên, tên đệm và họ; khi cưới, vợ thường lấy họ chồng, con theo họ bố. Ở Mỹ có vô số tên: tên truyền thống, tên từ Kinh Thánh, tên từ ngôn ngữ khác hoặc do bố mẹ tự nghĩ ra. Ở Mexico (nơi người nói sống), người ta có hai họ: họ bố và họ mẹ; vợ không đổi họ khi cưới, con lấy họ đầu của bố và họ đầu của mẹ. Cuối cùng là biệt danh: có biệt danh gắn sẵn với tên (Robert là Bob, Matthew là Matt, William là Bill), và gọi ai bằng biệt danh thường cho thấy hai người thân thiết.",
  "points": [
   {"text": "Mỹ: tên, tên đệm, họ; vợ lấy họ chồng, con theo họ bố; nhiều tên truyền thống lẫn tự sáng tạo.", "seg": 1},
   {"text": "Mexico: hai họ (bố và mẹ); vợ giữ nguyên họ; con lấy họ đầu của bố và họ đầu của mẹ.", "seg": 2},
   {"text": "Biệt danh: Robert là Bob, Matthew là Matt, William là Bill; gọi biệt danh thể hiện sự thân thiết.", "seg": 3}
  ],
  "vocab": [
   {"en": "first / middle / last name", "vi": "tên / tên đệm / họ"}, {"en": "naming custom", "vi": "phong tục đặt tên"},
   {"en": "traditional", "vi": "truyền thống"}, {"en": "biblical", "vi": "thuộc Kinh Thánh"},
   {"en": "invent", "vi": "sáng tạo ra"}, {"en": "keep", "vi": "giữ lại"},
   {"en": "nickname", "vi": "biệt danh"}, {"en": "close with", "vi": "thân thiết với"}
  ]
 },
 "segments": [
  {"title": "Tên người ở Mỹ", "start": 0, "end": 104.5,
   "summary": "Tên là chủ đề thú vị khi nói với người nước khác, vì mỗi nơi có phong tục riêng. Người Mỹ thường có ba tên: tên, tên đệm và họ. Khi cưới, vợ thường lấy họ chồng, và con lấy họ bố. Ở Mỹ có vô số tên: tên truyền thống dùng hàng thế kỷ, tên từ Kinh Thánh, và cả tên không truyền thống, lấy từ ngôn ngữ khác, biến thể từ tên có sẵn, hoặc do bố mẹ tự nghĩ ra.",
   "lines": [
    L(0.0, INTRO, INTRO_VI),
    L(7.5, "Before we start, remember to download the Listening Time podcast. And if you want my specialized training to help you understand native speakers, then become a Listening Time member. And if you want my advanced podcast episodes, then become a Listening Time family member.", "Trước khi bắt đầu, nhớ tải podcast Listening Time. Nếu muốn bài luyện chuyên sâu giúp hiểu người bản xứ, hãy trở thành thành viên Listening Time. Nếu muốn các tập podcast nâng cao, hãy trở thành thành viên gia đình Listening Time."),
    L(24.0, "Okay, today we're going to talk about names. This is a fun topic to talk about, especially with people from different countries. There are many different types of naming customs around the world.", "Hôm nay chúng ta sẽ nói về tên. Đây là chủ đề vui, nhất là khi nói với người từ các nước khác. Trên thế giới có rất nhiều phong tục đặt tên khác nhau."),
    L(38.0, "So let's talk a little bit about names in the US. Americans usually have three names, which we call the first name, middle name and last name.", "Hãy nói một chút về tên ở Mỹ. Người Mỹ thường có ba tên, gọi là tên, tên đệm và họ."),
    L(47.0, "When people get married, the wife usually takes her husband's last name. And then, if they have kids, their children take the father's last name.", "Khi kết hôn, người vợ thường lấy họ của chồng. Nếu có con, con cái lấy họ của bố."),
    L(57.5, "One thing that I want to note is that there are tons and tons of different names in the US. Obviously every country has a wide variety of names, but it seems like in the US there are even more names.", "Một điều tôi muốn nói là ở Mỹ có vô vàn tên khác nhau. Tất nhiên nước nào cũng có nhiều tên, nhưng có vẻ ở Mỹ còn nhiều hơn."),
    L(72.5, "Of course, there are many traditional names that have been used in English for many centuries, and there are many biblical names that people give their children.", "Tất nhiên có nhiều tên truyền thống được dùng trong tiếng Anh hàng thế kỷ, và nhiều tên trong Kinh Thánh mà người ta đặt cho con."),
    L(83.0, "But there are also many non-traditional names that people give their children. These names might come from other languages, or they might be variations of existing names, or they might be names that the parents invented. Parents can get very creative with children's names nowadays.", "Nhưng cũng có nhiều tên không truyền thống. Chúng có thể đến từ ngôn ngữ khác, là biến thể của tên có sẵn, hoặc do bố mẹ tự nghĩ ra. Ngày nay bố mẹ có thể rất sáng tạo khi đặt tên cho con.")
   ],
   "questions": [
    Q("Chi tiết", "How many names do Americans usually have?", ["Two", "Three: first, middle and last name", "Four", "One"], 1, "\"Americans usually have three names, which we call the first name, middle name and last name.\"", [3]),
    Q("Chi tiết", "In the US, what does the wife usually do when she gets married?", ["She keeps her own last name.", "She takes her husband's last name.", "She gets a new first name.", "She uses her mother's name."], 1, "\"The wife usually takes her husband's last name.\" Ở Mexico thì khác, xem đoạn 2.", [4]),
    Q("Chi tiết", "Where can non-traditional names come from?", ["Only from the Bible", "Other languages, variations of existing names, or names the parents invented", "Only from famous people", "The government chooses them"], 1, "\"These names might come from other languages… variations of existing names… names that the parents invented.\"", [7])
   ]},
  {"title": "Tên người ở Mexico", "start": 104.5, "end": 163.0,
   "summary": "Ở Mexico, nơi người nói sống, người ta có tên và tên đệm như ở Mỹ, nhưng có hai họ: họ thứ nhất là họ bố, họ thứ hai là họ mẹ, nên tên người Mexico thường dài hơn. Khi cưới, vợ không đổi họ mà giữ cả hai họ. Con cái lấy họ đầu của bố và họ đầu của mẹ làm hai họ của mình. Phong tục đặt tên ở hai nước khác nhau khá nhiều, và ở nước khác có thể còn khác hẳn.",
   "lines": [
    L(104.5, "Let me talk a little bit about naming customs in Mexico, where I live. Here, people have a first and a middle name like in the US, but they have two last names.", "Giờ tôi nói về phong tục đặt tên ở Mexico, nơi tôi sống. Ở đây người ta có tên và tên đệm như ở Mỹ, nhưng có hai họ."),
    L(113.5, "Their first last name is their father's last name, and their second last name is their mother's last name. So in general, Mexican names are longer than American names or names in other countries.", "Họ thứ nhất là họ của bố, họ thứ hai là họ của mẹ. Nên nhìn chung tên người Mexico dài hơn tên người Mỹ hay người ở các nước khác."),
    L(126.0, "When people get married in Mexico, the wife doesn't change her last name like in the US. She keeps both of her last names.", "Khi cưới ở Mexico, người vợ không đổi họ như ở Mỹ. Cô ấy giữ cả hai họ của mình."),
    L(134.5, "And then, if they have children, their children take their father's first last name and their mother's first last name. These two names become their two last names.", "Nếu có con, con cái lấy họ thứ nhất của bố và họ thứ nhất của mẹ. Hai họ này thành hai họ của con."),
    L(144.0, "So as you can see, the naming customs are pretty different in these two countries. And in other countries around the world, the naming customs might be completely different from Mexico or the US.", "Như bạn thấy, phong tục đặt tên ở hai nước này khá khác nhau. Và ở các nước khác trên thế giới, phong tục có thể hoàn toàn khác Mexico hay Mỹ.")
   ],
   "questions": [
    Q("Chi tiết", "Where does the speaker live?", ["In the US", "In Mexico", "In Spain", "In Canada"], 1, "\"Naming customs in Mexico, where I live.\"", [0]),
    Q("Chi tiết", "In Mexico, what is a person's second last name?", ["Their father's last name", "Their mother's last name", "Their grandfather's name", "Their nickname"], 1, "\"Their first last name is their father's last name, and their second last name is their mother's last name.\"", [1]),
    Q("Chi tiết", "What happens to a woman's last names when she gets married in Mexico?", ["She takes her husband's last name.", "She keeps both of her last names.", "She drops her mother's last name.", "She chooses a new name."], 1, "\"The wife doesn't change her last name like in the US. She keeps both of her last names.\"", [2]),
    Q("Suy luận", "Why are Mexican names generally longer than American names?", ["They have three first names.", "They have two last names.", "They use nicknames.", "They add their city's name."], 1, "Người Mexico có hai họ (họ bố và họ mẹ), \"so in general, Mexican names are longer\".", [0, 1])
   ]},
  {"title": "Biệt danh", "start": 163.0, "end": 252.0,
   "summary": "Biệt danh là tên người khác gọi mình nhưng không phải tên thật. Một số tên có biệt danh đi kèm sẵn: Robert là Bob, Matthew là Matt, William là Bill. Ngoài ra nhiều người đặt biệt danh riêng cho bạn bè, người thân. Khi ai đó gọi bạn bằng biệt danh, đó thường là dấu hiệu họ thân thiết, thoải mái với bạn, và điều này đúng ở hầu hết các nước. Hồi nhỏ anh cũng có vài biệt danh.",
   "lines": [
    L(163.0, "Now let's talk a little bit about nicknames. These are names that people call other people that aren't their real names.", "Giờ hãy nói về biệt danh. Đây là những cái tên người ta gọi nhau, không phải tên thật."),
    L(170.5, "There are certain names in different languages that have an accompanying nickname. For example, in English, people named Robert might be called Bob sometimes, people named Matthew might be called Matt, and people named William might be called Bill.", "Trong các ngôn ngữ có một số tên đi kèm biệt danh. Ví dụ trong tiếng Anh, người tên Robert đôi khi được gọi là Bob, Matthew được gọi là Matt, và William được gọi là Bill."),
    L(188.0, "These are nicknames that are automatically associated with these names. However, many people give more personal nicknames to their friends or family members.", "Đây là những biệt danh tự động gắn với các tên đó. Tuy nhiên, nhiều người còn đặt biệt danh riêng cho bạn bè hoặc người thân."),
    L(197.5, "And when people call you by your nickname, it's often a sign that these people are close with you. They feel more comfortable with you, and so they feel like they can call you by your nickname. I think this is the case in most countries.", "Khi ai đó gọi bạn bằng biệt danh, đó thường là dấu hiệu họ thân với bạn. Họ thấy thoải mái hơn với bạn nên cảm thấy có thể gọi bạn bằng biệt danh. Tôi nghĩ ở hầu hết các nước đều vậy."),
    L(212.5, "I had a couple different nicknames when I was young, and I called some of my friends by their nicknames. How about you? Do you have a nickname?", "Hồi nhỏ tôi có vài biệt danh, và tôi cũng gọi vài người bạn bằng biệt danh. Còn bạn? Bạn có biệt danh không?"),
    L(222.0, OUTRO_POD, OUTRO_POD_VI)
   ],
   "questions": [
    Q("Từ trong ngữ cảnh", "What is a \"nickname\"?", ["Your last name", "A name people call you that isn't your real name", "Your middle name", "A name in another language"], 1, "\"These are names that people call other people that aren't their real names.\"", [0]),
    Q("Chi tiết", "In English, what nickname might someone named William have?", ["Will or Bob", "Bill", "Matt", "Robbie"], 1, "\"People named William might be called Bill.\" Bob là của Robert, Matt là của Matthew.", [1]),
    Q("Suy luận", "What does it often mean when people call you by your nickname?", ["They don't remember your real name.", "They are close with you and feel comfortable with you.", "They are angry with you.", "They don't know you well."], 1, "\"It's often a sign that these people are close with you. They feel more comfortable with you.\"", [3]),
    Q("Chi tiết", "Did the speaker have nicknames when he was young?", ["No, never", "Yes, a couple of different nicknames", "Only one, Bob", "He doesn't remember"], 1, "\"I had a couple different nicknames when I was young.\"", [4])
   ]}
 ]})

for v in videos:
    v["topic"] = "doi-song"
    v["levelOverride"] = "A"
    v["levelNote"] = "Kênh Listening Time gắn nhãn A2"
    for i, s in enumerate(v["segments"], 1):
        s["id"] = i
    v = {k: v[k] for k in ("id", "topic", "youtubeId", "title", "duration", "levelOverride", "levelNote", "summary", "segments")}
    json.dump(v, open(os.path.join(OUT, v["id"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", v["id"])
