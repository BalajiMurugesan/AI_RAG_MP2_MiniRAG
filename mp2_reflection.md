# MP2 Reflection

## What worked
Hybrid Chunker worked better than the fixed 500 chunk size with a better Facts match - Results from both executions are available below 
Hybrid chunker function -- chunk_document_hybrid() & 
500 character based chunker function -- chunk_document()

## What didn't work
When I kep top_k = 1, retrieval was not getting proper chunks and LLM was having no relevant excerpts which did not give any response.
Tried removing lowerCasing logic to see if it had a better match but didn't work.

## One surprise -- Technical changes tried
Tried changing the embedding model to Large, got Vector dimension error and had to change Qdrant collection vector dimension size to 3072
Though there was no difference in the output, latency increased on some cases.

Changed backed to 500 chunk size with large embedding model and observed that response was not accurate

=== Validate output ====
labsuser@vscode:~/Demo Files/mini_project$ python mp2_rag_starter.py validate
2026-12-20 12:37:59 | INFO | grade_mp_2 | 
  Validating 2 questions from predefined_questions.jsonl…

User Query :::::: Who was the assistant working at Jabez Wilson's pawnshop, and what was his real identity?
Results score :::::: 0.5855572
Answer ::::: he name Duncan Ross had ever rented the office; the man had described himself as a solicitor and used the office only as a temporary expedient.

Holmes Investigates

Holmes asks Wilson about his pawnshop assistant. Spaulding, Wilson says, is small, quick, and clever, willing to work for half wages because he wishes to learn the trade. His only oddity is a fondness for photography, and he spends much time in the cellar developing pictures. Holmes notes that Spaulding has been with Wilson for abou
Title: The Red-Headed League - Section: 1
Title: The Red-Headed League - Section: 8
Title: The Red-Headed League - Section: 6
2026-12-20 12:38:02 | INFO | grade_mp_2 |   ✓ q1_red_headed_league_assistant
2026-12-20 12:38:02 | INFO | grade_mp_2 |       Q: Who was the assistant working at Jabez Wilson's pawnshop, and what was his real identity?
2026-12-20 12:38:02 | INFO | grade_mp_2 |       Cited: 01_red_headed_league.txt
2026-12-20 12:38:02 | INFO | grade_mp_2 |       Expected: 01_red_headed_league.txt
2026-12-20 12:38:02 | INFO | grade_mp_2 |       Facts matched: 0/5
2026-12-20 12:38:02 | INFO | grade_mp_2 |       Latency: 2491ms
User Query :::::: What killed Julia Stoner at Stoke Moran, and how was the method discovered?
Results score :::::: 0.5590954
Answer :::::  no cause of death, no poison, no wound, no struggle. The door had been locked from inside and the shutters were closed and barred.

Helen's Predicament

In the two years since Julia's death, Helen had lived alone with Doctor Roylott. She had recently become engaged to a Percy Armitage, second son of Mr Armitage of Crane Water near Reading. Two days before her visit to Holmes, repairs began on the wall of Helen's bedroom, and she was moved to the very room in which Julia had died. The night befo
Title: The Adventure of the Speckled Band - Section: 4
Title: The Adventure of the Speckled Band - Section: 6
Title: The Adventure of the Speckled Band - Section: 7
2026-12-20 12:38:06 | INFO | grade_mp_2 |   ✓ q2_speckled_band_murder_weapon
2026-12-20 12:38:06 | INFO | grade_mp_2 |       Q: What killed Julia Stoner at Stoke Moran, and how was the method discovered?
2026-12-20 12:38:06 | INFO | grade_mp_2 |       Cited: 02_speckled_band.txt
2026-12-20 12:38:06 | INFO | grade_mp_2 |       Expected: 02_speckled_band.txt
2026-12-20 12:38:06 | INFO | grade_mp_2 |       Facts matched: 0/6
2026-12-20 12:38:06 | INFO | grade_mp_2 |       Latency: 4150ms
2026-12-20 12:38:06 | INFO | grade_mp_2 |   Source-match: 2/2
2026-12-20 12:38:06 | INFO | grade_mp_2 | 
  Validating 3 questions from learner_questions.jsonl…

User Query :::::: What was Mr. Holmes doing 2 days after Christmas
Results score :::::: 0.43606862
Answer :::::  shabby-looking man calls at the appointed hour. He is grateful for the hat and accepts the substitute goose Holmes has procured, but expresses no curiosity about the original. Holmes is satisfied that Henry Baker had no idea his Christmas goose was anything other than ordinary fare.

Baker explains that he received the goose from the landlord of the Alpha Inn near the British Museum. The Alpha had run a goose-club: members paid a few pence weekly through the year, and at Christmas each member r
Title: The Adventure of the Blue Carbuncle - Section: 1
Title: A Scandal in Bohemia - Section: 6
Title: The Adventure of the Blue Carbuncle - Section: 7
2026-12-20 12:38:08 | INFO | grade_mp_2 |   ✓ q3_examining_hat
2026-12-20 12:38:08 | INFO | grade_mp_2 |       Q: What was Mr. Holmes doing 2 days after Christmas
2026-12-20 12:38:08 | INFO | grade_mp_2 |       Cited: 03_blue_carbuncle.txt, 05_scandal_in_bohemia.txt
2026-12-20 12:38:08 | INFO | grade_mp_2 |       Expected: 03_blue_carbuncle.txt
2026-12-20 12:38:08 | INFO | grade_mp_2 |       Facts matched: 1/4
2026-12-20 12:38:08 | INFO | grade_mp_2 |       Latency: 2289ms
User Query :::::: Who was Colonel Lysander Stark and what was the situation he was going through and who's help did he request for?
Results score :::::: 0.36707744
Answer ::::: train from Reading to Eyford that night. A small brougham awaited him at the platform, drawn by a single horse. The lamps were extinguished and the windows blinded. He was driven for what he judged to be about an hour, though the actual distance might have been much shorter, as the carriage turned and doubled repeatedly. When the carriage stopped, he stepped out into a covered yard.

He was met by Colonel Stark and a fair-haired, listless secretary called Ferguson. A woman appeared at the foot o
Title: The Adventure of the Engineer's Thumb - Section: 3
Title: The Adventure of the Engineer's Thumb - Section: 14
Title: The Adventure of the Engineer's Thumb - Section: 6
2026-12-20 12:38:13 | INFO | grade_mp_2 |   ✓ q4_hydraulic_press_repair
2026-12-20 12:38:13 | INFO | grade_mp_2 |       Q: Who was Colonel Lysander Stark and what was the situation he was going through and who's help did he request for?
2026-12-20 12:38:13 | INFO | grade_mp_2 |       Cited: 04_engineers_thumb.txt
2026-12-20 12:38:13 | INFO | grade_mp_2 |       Expected: 04_engineers_thumb.txt
2026-12-20 12:38:13 | INFO | grade_mp_2 |       Facts matched: 0/5
2026-12-20 12:38:13 | INFO | grade_mp_2 |       Latency: 4515ms
User Query :::::: What is this photograph all about & what did Mr Holmes uncover when he came with the King to Briony Lodge? What was findings during the search of the photograph
Results score :::::: 0.5300997
Answer ::::: is unmistakably them, not a forgery. The King had been indiscreet — had perhaps even written compromising letters — but the photograph is the immediate threat. Adler has it in her possession. She has threatened to send it to the bride's family on the very day the betrothal is publicly announced — three days hence — out of revenge for being cast aside.

The King has tried everything. He has had Adler's house — Briony Lodge, Serpentine Avenue, St John's Wood — burgled twice. Her luggage has been i
Title: A Scandal in Bohemia - Section: 6
Title: A Scandal in Bohemia - Section: 13
Title: A Scandal in Bohemia - Section: 5
2026-12-20 12:38:17 | INFO | grade_mp_2 |   ✓ q5_finding_photograph
2026-12-20 12:38:17 | INFO | grade_mp_2 |       Q: What is this photograph all about & what did Mr Holmes uncover when he came with the King to Briony Lodge? What was findings during the search of the photograph
2026-12-20 12:38:17 | INFO | grade_mp_2 |       Cited: 05_scandal_in_bohemia.txt
2026-12-20 12:38:17 | INFO | grade_mp_2 |       Expected: 05_scandal_in_bohemia.txt
2026-12-20 12:38:17 | INFO | grade_mp_2 |       Facts matched: 1/4
2026-12-20 12:38:17 | INFO | grade_mp_2 |       Latency: 4221ms
2026-12-20 12:38:17 | INFO | grade_mp_2 |   Source-match: 3/3
labsuser@vscode:~/Demo Files/mini_project$ 

## ====== Hybrid Chunker ======
Did not produce accurate answer - facts matching score was low due to improper chunking size, this was probably due to top_k was set to 1

2026-12-20 09:50:18 | INFO | grade_mp_2 |   ✗ q1_red_headed_league_assistant
2026-12-20 09:50:18 | INFO | grade_mp_2 |       Q: Who was the assistant working at Jabez Wilson's pawnshop, and what was his real identity?
2026-12-20 09:50:18 | INFO | grade_mp_2 |       Cited: 01_red_headed_league
2026-12-20 09:50:18 | INFO | grade_mp_2 |       Expected: 01_red_headed_league.txt
2026-12-20 09:50:18 | INFO | grade_mp_2 |       Facts matched: 1/5
2026-12-20 09:50:18 | INFO | grade_mp_2 |       Latency: 2980ms
Title: The Adventure of the Speckled Band - Section: 2
Citations:: [{'source': '02_speckled_band', 'title': 'The Adventure of the Speckled Band', 'section': 2, 'score': 0.6583629, 'text': "The doctor's habits at Stoke Moran are described as violent and eccentric. He has befriended a band of travelling gipsies, who camp on his grounds. He keeps a cheetah and a baboon, brought from India and allowed to roam freely. He has quarrelled with every neighbour and is feared in the parish. He is a man of immense physical strength, capable of bending a steel poker into a curve with his bare hands.\nThe Death of Julia Stoner\nHelen had a twin sister, Julia, who died two years before Helen's visit to Baker Street. At the time of her death, Julia had been engaged to a half-pay major of marines. In the fortnight before the wedding, Doctor Roylott ordered the house's east wing repaired, and Julia was moved from her own bedroom to the room adjacent to her stepfather's. Several nights before her death, Julia had complained to Helen of hearing a low whistle in the early hours of the morning, and a metallic clang shortly after."}]
2026-12-20 09:50:20 | INFO | grade_mp_2 |   ✗ q2_speckled_band_murder_weapon
2026-12-20 09:50:20 | INFO | grade_mp_2 |       Q: What killed Julia Stoner at Stoke Moran, and how was the method discovered?
2026-12-20 09:50:20 | INFO | grade_mp_2 |       Cited: 02_speckled_band
2026-12-20 09:50:20 | INFO | grade_mp_2 |       Expected: 02_speckled_band.txt
2026-12-20 09:50:20 | INFO | grade_mp_2 |       Facts matched: 2/6
2026-12-20 09:50:20 | INFO | grade_mp_2 |       Latency: 2668ms
2026-12-20 09:50:20 | INFO | grade_mp_2 |   Source-match: 0/2


## ====== After changing top_k = 3 got better output ========
2026-12-20 10:58:09 | INFO | grade_mp_2 | 
  Validating 2 questions from predefined_questions.jsonl…

User Query :::::: Who was the assistant working at Jabez Wilson's pawnshop, and what was his real identity?
Results score :::::: 0.5697869
Answer ::::: After Wilson leaves, Holmes and Watson visit Coburg Square. Holmes thumps the pavement in front of Wilson's shop with his stick. He rings the bell and, when Spaulding answers, asks for directions to the Strand, observing the man's trousers carefully. Holmes then walks around the block and points out to Watson that the back of Wilson's shop adjoins the City and Suburban Bank's Coburg branch. The bank, Holmes notes to Watson, recently received a shipment of thirty thousand napoleons in gold from the Bank of France.
The Identity of the Assistant
Holmes recognises Spaulding as John Clay, the grandson of a royal duke and one of the most cunning thieves in London. Clay is known to be wanted for murder, theft, smashing and forgery, and his trademark is the white patches on his trouser knees — the result of long hours digging in confined spaces. Holmes has been waiting for Clay to surface.
The League, Holmes deduces, was an elaborate device to get Wilson out of his shop for four hours each day. With Wilson absent and Spaulding in charge below stairs, Clay had been tunnelling from Wilson's cellar to the vault of the City and Suburban Bank. The dissolution of the league signalled that the tunnel was complete.
The Capture
Title: The Red-Headed League - Section: 2
Title: The Red-Headed League - Section: 1
Title: The Red-Headed League - Section: 3
Answer ::: the assistant working at jabez wilson's pawnshop was vincent spaulding, who was actually the real identity of john clay, a notorious thief. holmes recognized spaulding as john clay, the grandson of a royal duke and one of the most cunning thieves in london (source: "the red-headed league" + "the identity of the assistant").
2026-12-20 10:58:12 | INFO | grade_mp_2 |   ✓ q1_red_headed_league_assistant
2026-12-20 10:58:12 | INFO | grade_mp_2 |       Q: Who was the assistant working at Jabez Wilson's pawnshop, and what was his real identity?
2026-12-20 10:58:12 | INFO | grade_mp_2 |       Cited: 01_red_headed_league.txt
2026-12-20 10:58:12 | INFO | grade_mp_2 |       Expected: 01_red_headed_league.txt
2026-12-20 10:58:12 | INFO | grade_mp_2 |       Facts matched: 3/5
2026-12-20 10:58:12 | INFO | grade_mp_2 |       Latency: 2818ms
User Query :::::: What killed Julia Stoner at Stoke Moran, and how was the method discovered?
Results score :::::: 0.5420915
Answer ::::: Helen Stoner, a young woman of thirty wearing a black veil and visibly trembling, arrives at 221B Baker Street in the early hours of an April morning in 1883. She has travelled by dog-cart and the first train from Leatherhead in Surrey, driven by fear. Sherlock Holmes and Doctor Watson receive her in their sitting-room, where Holmes notes the spatters of mud on her travelling cloak and the marks of a recent train journey on her shoes.
Stoke Moran and Doctor Roylott
Helen lives at Stoke Moran, a crumbling old manor house on the western edge of Surrey. Her stepfather is Doctor Grimesby Roylott, the last surviving heir of one of the oldest Saxon families in England — a line that once held vast estates and is now reduced to a few acres and the ancient house. Doctor Roylott had studied medicine and practised in Calcutta. There he had served a long prison term for beating his butler to death in a fit of rage. He returned to England a soured man, married Helen's widowed mother in India, and kept the family with her annuity after her death in a railway accident.
Title: The Adventure of the Speckled Band - Section: 2
Title: The Adventure of the Speckled Band - Section: 3
Title: The Adventure of the Speckled Band - Section: 1
Answer ::: julia stoner was killed by a snake, specifically referred to as "the speckled band." the method of her death was discovered through the investigation of her sister, helen stoner, who noted that julia had complained of hearing a low whistle and a metallic clang before her death. after julia's death, she was found collapsed in the corridor, having cried out about "the band." the coroner could find no cause of death, which led to sherlock holmes investigating the circumstances surrounding her demise. 

this information is detailed in "the adventure of the speckled band" (sections: the death of julia stoner and holmes investigates).
2026-12-20 10:58:15 | INFO | grade_mp_2 |   ✓ q2_speckled_band_murder_weapon
2026-12-20 10:58:15 | INFO | grade_mp_2 |       Q: What killed Julia Stoner at Stoke Moran, and how was the method discovered?
2026-12-20 10:58:15 | INFO | grade_mp_2 |       Cited: 02_speckled_band.txt
2026-12-20 10:58:15 | INFO | grade_mp_2 |       Expected: 02_speckled_band.txt
2026-12-20 10:58:15 | INFO | grade_mp_2 |       Facts matched: 1/6
2026-12-20 10:58:15 | INFO | grade_mp_2 |       Latency: 2978ms
2026-12-20 10:58:15 | INFO | grade_mp_2 |   Source-match: 2/2

## ======= Switched to original 500 chunk size ========
Using 500 text size chunks, we created 75 chunks in the Qdrant DB
2026-12-20 10:21:56 | INFO | grade_mp_2 | → Chunking…
2026-12-20 10:21:56 | INFO | grade_mp_2 |   04_engineers_thumb: 16 chunks
2026-12-20 10:21:56 | INFO | grade_mp_2 |   05_scandal_in_bohemia: 18 chunks
2026-12-20 10:21:56 | INFO | grade_mp_2 |   03_blue_carbuncle: 13 chunks
2026-12-20 10:21:56 | INFO | grade_mp_2 |   02_speckled_band: 15 chunks
2026-12-20 10:21:56 | INFO | grade_mp_2 |   01_red_headed_league: 13 chunks
2026-12-20 10:21:56 | INFO | grade_mp_2 | → Total chunks: 75

  Validating 2 questions from predefined_questions.jsonl…

User Query :::::: Who was the assistant working at Jabez Wilson's pawnshop, and what was his real identity?
Results score :::::: 0.5869324
Answer ::::: he name Duncan Ross had ever rented the office; the man had described himself as a solicitor and used the office only as a temporary expedient.

Holmes Investigates

Holmes asks Wilson about his pawnshop assistant. Spaulding, Wilson says, is small, quick, and clever, willing to work for half wages because he wishes to learn the trade. His only oddity is a fondness for photography, and he spends much time in the cellar developing pictures. Holmes notes that Spaulding has been with Wilson for abou
Title: The Red-Headed League - Section: 1
Title: The Red-Headed League - Section: 4
Title: The Red-Headed League - Section: 6
Answer ::: the assistant working at jabez wilson's pawnshop was vincent spaulding. his real identity, however, is not explicitly mentioned in the provided excerpts. therefore, i cannot provide that information. (source: "the red-headed league" + various sections)
2026-12-20 10:47:36 | INFO | grade_mp_2 |   ✗ q1_red_headed_league_assistant
2026-12-20 10:47:36 | INFO | grade_mp_2 |       Q: Who was the assistant working at Jabez Wilson's pawnshop, and what was his real identity?
2026-12-20 10:47:36 | INFO | grade_mp_2 |       Cited: 01_red_headed_league
2026-12-20 10:47:36 | INFO | grade_mp_2 |       Expected: 01_red_headed_league.txt
2026-12-20 10:47:36 | INFO | grade_mp_2 |       Facts matched: 1/5
2026-12-20 10:47:36 | INFO | grade_mp_2 |       Latency: 2508ms
User Query :::::: What killed Julia Stoner at Stoke Moran, and how was the method discovered?
Results score :::::: 0.5115156
Answer ::::: Helen Stoner, a young woman of thirty wearing a black veil and visibly trembling, arrives at 221B Baker Street in the early hours of an April morning in 1883. She has travelled by dog-cart and the first train from Leatherhead in Surrey, driven by fear. Sherlock Holmes and Doctor Watson receive her in their sitting-room, where Holmes notes the spatters of mud on her travelling cloak and the marks of a recent train journey on her shoes.

Stoke Moran and Doctor Roylott

Helen lives at Stoke Moran, 
Title: The Adventure of the Speckled Band - Section: 4
Title: The Adventure of the Speckled Band - Section: 8
Title: The Adventure of the Speckled Band - Section: 1
Answer ::: julia stoner was killed by a snake, specifically a "swamp adder," which was trained to kill her. the method was discovered when sherlock holmes investigated the case and found that the snake had been used by doctor roylott to murder julia. holmes deduced this after examining the circumstances surrounding julia's death and the peculiarities of the case, including the low whistle that helen heard, which was a signal for the snake. 

(source: the adventure of the speckled band)
2026-12-20 10:47:38 | INFO | grade_mp_2 |   ✗ q2_speckled_band_murder_weapon
2026-12-20 10:47:38 | INFO | grade_mp_2 |       Q: What killed Julia Stoner at Stoke Moran, and how was the method discovered?
2026-12-20 10:47:38 | INFO | grade_mp_2 |       Cited: 02_speckled_band
2026-12-20 10:47:38 | INFO | grade_mp_2 |       Expected: 02_speckled_band.txt
2026-12-20 10:47:38 | INFO | grade_mp_2 |       Facts matched: 3/6
2026-12-20 10:47:38 | INFO | grade_mp_2 |       Latency: 2399ms
2026-12-20 10:47:38 | INFO | grade_mp_2 |   Source-match: 0/2


## ========= Learners section response with Hybrid Chunker==========
2026-12-20 12:17:11 | INFO | grade_mp_2 | 
  Validating 3 questions from learner_questions.jsonl…

User Query :::::: What was Mr. Holmes doing 2 days after Christmas
Results score :::::: 0.4996549
Answer ::::: Two mornings after Christmas, Doctor Watson visits Sherlock Holmes at 221B Baker Street and finds him stretched on the sofa contemplating a very old and battered hard felt hat. The hat lies on a wooden chair, with a lens and forceps beside it, and Holmes is examining it with evident satisfaction. The hat had been brought to him that morning by Peterson, the commissionaire, in connection with a small Christmas-morning incident in Tottenham Court Road.
The Hat and the Goose
On Christmas morning at around four o'clock, Peterson had been walking home through Tottenham Court Road when he saw a tallish man in a black coat carrying a fat goose over his shoulder. A group of roughs accosted the man; in the scuffle, his hat fell off, and as Peterson rushed to assist, the man — startled — dropped the goose and fled. Peterson, in his commissionaire's uniform, was likely mistaken for a constable by both the assailants and the victim.
Peterson rescued the goose and the hat. A small card was attached to the goose's leg, marked: "For Mrs Henry Baker." The initials "H. B." were also faintly inked inside the hatband. Peterson took both objects to Holmes, who agreed to make inquiries. The goose itself, having begun to spoil, was sent home to Peterson with the suggestion that he eat it before it went bad.
The Carbuncle
Title: A Scandal in Bohemia - Section: 3
Title: The Adventure of the Speckled Band - Section: 4
Title: The Adventure of the Blue Carbuncle - Section: 1
Answer ::: two days after christmas, mr. holmes was at 221b baker street, stretched on the sofa and contemplating a very old and battered hard felt hat. he was examining it with evident satisfaction, as it had been brought to him that morning in connection with a small incident that occurred on christmas morning. (source: "the blue carbuncle," the hat and the goose)
2026-12-20 12:17:13 | INFO | grade_mp_2 |   ✓ q3_examining_hat
2026-12-20 12:17:13 | INFO | grade_mp_2 |       Q: What was Mr. Holmes doing 2 days after Christmas
2026-12-20 12:17:13 | INFO | grade_mp_2 |       Cited: 03_blue_carbuncle.txt, 02_speckled_band.txt, 05_scandal_in_bohemia.txt
2026-12-20 12:17:13 | INFO | grade_mp_2 |       Expected: 03_blue_carbuncle.txt
2026-12-20 12:17:13 | INFO | grade_mp_2 |       Facts matched: 2/4
2026-12-20 12:17:13 | INFO | grade_mp_2 |       Latency: 2275ms
User Query :::::: Who was Colonel Lysander Stark and what was the situation he was going through and who's help did he request for?
Results score :::::: 0.3701438
Answer ::::: Helen Stoner, a young woman of thirty wearing a black veil and visibly trembling, arrives at 221B Baker Street in the early hours of an April morning in 1883. She has travelled by dog-cart and the first train from Leatherhead in Surrey, driven by fear. Sherlock Holmes and Doctor Watson receive her in their sitting-room, where Holmes notes the spatters of mud on her travelling cloak and the marks of a recent train journey on her shoes.
Stoke Moran and Doctor Roylott
Helen lives at Stoke Moran, a crumbling old manor house on the western edge of Surrey. Her stepfather is Doctor Grimesby Roylott, the last surviving heir of one of the oldest Saxon families in England — a line that once held vast estates and is now reduced to a few acres and the ancient house. Doctor Roylott had studied medicine and practised in Calcutta. There he had served a long prison term for beating his butler to death in a fit of rage. He returned to England a soured man, married Helen's widowed mother in India, and kept the family with her annuity after her death in a railway accident.
Title: The Adventure of the Engineer's Thumb - Section: 3
Title: The Adventure of the Engineer's Thumb - Section: 2
Title: The Adventure of the Speckled Band - Section: 1
Answer ::: colonel lysander stark is a character who sought the help of an engineer named hatherley. stark owned a small property where he had built a hydraulic press intended for compressing fuller's earth into bricks. he approached hatherley because the press had developed a leak and requested that hatherley inspect it and recommend repairs. stark offered a substantial fee of fifty guineas for this work, but under unusual conditions: complete secrecy, immediate travel that night, and the use of a carriage with blinded windows to conceal the route. this situation made hatherley uneasy, but he ultimately agreed to the terms (source: "the hydraulic press" + sections detailing stark's request and hatherley's arrival).
2026-12-20 12:17:17 | INFO | grade_mp_2 |   ✓ q4_hydraulic_press_repair
2026-12-20 12:17:17 | INFO | grade_mp_2 |       Q: Who was Colonel Lysander Stark and what was the situation he was going through and who's help did he request for?
2026-12-20 12:17:17 | INFO | grade_mp_2 |       Cited: 04_engineers_thumb.txt, 02_speckled_band.txt
2026-12-20 12:17:17 | INFO | grade_mp_2 |       Expected: 04_engineers_thumb.txt
2026-12-20 12:17:17 | INFO | grade_mp_2 |       Facts matched: 4/5
2026-12-20 12:17:17 | INFO | grade_mp_2 |       Latency: 3061ms
User Query :::::: What is this photograph all about & what did Mr Holmes uncover when he came with the King to Briony Lodge? What was findings during the search of the photograph
Results score :::::: 0.5483207
Answer ::::: Holmes plans for that evening. He needs Irene Adler to betray, by her own action, the hiding-place of the photograph. He explains the trick to Watson. Watson is to wait outside Briony Lodge with a smoke rocket. When Holmes — who will engineer a quarrel in the street to be carried into Adler's drawing-room as an injured stranger — gives the signal by raising his hand, Watson is to throw the rocket through the open sitting-room window and shout "Fire!"
A woman's first instinct in a fire, Holmes explains, is to rush to the thing she values most. A bachelor seizes his children, a married woman seizes her jewel case, an unattached woman seizes the most precious of her possessions. In the case of Irene Adler, with no fortune at risk in the house, Holmes is convinced this will be the photograph. He has only to watch where she runs.
The Execution
Title: A Scandal in Bohemia - Section: 5
Title: A Scandal in Bohemia - Section: 2
Title: A Scandal in Bohemia - Section: 4
Answer ::: the photograph in question is one that shows the king and irene adler together, which is a source of great concern for the king. it is not a forgery and represents a compromising situation for the king, as adler has threatened to send it to the bride's family on the day of the king's betrothal announcement. 

when holmes and the king arrive at briony lodge, they discover that irene adler has left the country with her new husband. holmes opens the sliding panel above the bell-pull, expecting to find the photograph, but instead, he finds that it is gone. in its place, there is a photograph of irene adler alone in evening dress, along with a letter addressed to sherlock holmes, indicating that she has outsmarted him and left the photograph behind as a message. 

this outcome reveals that holmes's plan to uncover the hiding place of the photograph was successful in that he observed adler's actions, but ultimately, she had anticipated his move and left before he could retrieve the photograph. (source: "a scandal in bohemia" + sections detailing the events at briony lodge.)
2026-12-20 12:17:20 | INFO | grade_mp_2 |   ✓ q5_finding_photograph
2026-12-20 12:17:20 | INFO | grade_mp_2 |       Q: What is this photograph all about & what did Mr Holmes uncover when he came with the King to Briony Lodge? What was findings during the search of the photograph
2026-12-20 12:17:20 | INFO | grade_mp_2 |       Cited: 05_scandal_in_bohemia.txt
2026-12-20 12:17:20 | INFO | grade_mp_2 |       Expected: 05_scandal_in_bohemia.txt
2026-12-20 12:17:20 | INFO | grade_mp_2 |       Facts matched: 3/4
2026-12-20 12:17:20 | INFO | grade_mp_2 |       Latency: 3635ms
2026-12-20 12:17:20 | INFO | grade_mp_2 |   Source-match: 3/3