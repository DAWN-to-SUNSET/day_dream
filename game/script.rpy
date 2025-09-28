# 遊戲腳本位於此檔案。
scene bg-frontpage
# 宣告該遊戲使用的角色。 color 參數
# 為角色的名稱著色。

define bPawn       = Character("You")
define bKnight     = Character("The Knight")
define bKing       = Character("The King")
define bBishoop    = Character("The Bishop")
define bRook       = Character("The Rook")
define general     = Character("The General")
define villager    = Character("The Villagar")
define bQween      = Character("The Qween")
define wPawn       = Character("The Pawn")
define chessPlayer = Character("The Chess Player", color="#000000")
define realplayer  = Character("Real Player", color="#666666")

$ renpy.music.set_volume(1.0, channel='sound')
$ renpy.music.set_volume(1.0, channel='voice')
$ renpy.music.set_volume(1.0, channel='music')


# 遊戲從這裡開始。
label splashscreen:
    scene bg-frontpage with fade
    "點擊螢幕或按任意鍵開始……"
    $ renpy.pause(2, hard=True)   # 等待 2 秒可被點擊跳過
    return

label start:

    # 顯示背景。 預設情況下，它使用佔位符，但您可以
    # 將檔案（名為 "bg room.png" 或 "bg room.jpg"）新增至
    # images 目錄來顯示它。

    scene bg-jungle

    # 這顯示了一個角色精靈。 使用了佔位符，但您可以
    # 透過將名為 "eileen happy.png" 的檔案
    # 新增至 images 目錄來取代它。

    show b-pawn at left

    # 這些顯示對話行。
    label scene1:

        voice "game\audio\audio-20250928T035858Z-1-001\audio\幕1"
        bPawn "這是……哪裡？這具身體是誰的？"
        play sound "game/audio/幕1/1.2.ogg"
        bPawn "我的記憶呢？？？？"
        "劇烈頭痛，低頻顫動音與心跳加速。"
        play sound "game/audio/幕1/1.3.ogg"
        chessPlayer "醒了。歡迎回來，孩子。"
        show chess-player at right
        play sound "game/audio/幕1/1.4.ogg"
        bPawn "我感覺像被什麼吞了。"
        play sound "game/audio/幕1/1.5.ogg"
        chessPlayer "不是被吞，是被穿上。它適合你。"
        play sound "game/audio/幕1/1.6.ogg"
        bPawn "穿上……穿上什麼？"
        play sound "game/audio/幕1/1.7.ogg"
        chessPlayer "你現在擁有決定的手，但這不重要的孩子，你會知道我在說什麼的。遲早……"
        play sound "game/audio/幕1/1.8.ogg"
        bPawn "決定什麼？我為誰決定？"
        play sound "game/audio/幕1/1.9.ogg"
        chessPlayer "為棋盤。為了讓秩序聽你的聲音。"
        play sound "game/audio/幕1/1.10.ogg"
        bPawn "那是什麼？那要怎麼做？我要做什麼？"
        play sound "game/audio/幕1/1.11.ogg"
        chessPlayer "拿起灰，把夜給他們。學會溫度的代價。"
        play sound "game/audio/幕1/1.12.ogg"
        bPawn "我……我聽見你了。"
        play sound "game/audio/幕1/1.13.ogg"
        chessPlayer "很好。走吧，做你該做的。"
        jump scene2

    label scene2:
        scene bg-village with vpunch
        show b-pawn at left
        show chess-player at right

        voice "game\audio\audio-20250928T035858Z-1-001\audio\幕2\2.1.ogg"
        chessPlayer "進去。讓火光替他們說話。"
        voice "game\audio\audio-20250928T035858Z-1-001\audio\幕2\2.2.ogg"
        bPawn "我……真的要這樣做嗎？"
        voice "game\audio\audio-20250928T035858Z-1-001\audio\幕2\2.3.ogg"
        chessPlayer "做。收回那些溫度，讓棋盤清醒。"
        hide chess-player
        show wv-pawn at right
        voice "game\audio\audio-20250928T035858Z-1-001\audio\幕2\2.4.ogg"
        villager "你好我的同伴，真高興在戰火下又多了一個倖存的朋友。"
        hide wv-pawn
        show bv-pawn at right
        voice "game\audio\audio-20250928T035858Z-1-001\audio\幕2\2.5.ogg"
        villager "快來吧，烤個火，以免凍著了我親愛的朋友。"
        hide bv-pawn
        show wv-pawn at right
        hide b-pawn
        show b-pawnwithtorch at center
        show chess-player at left
        voice "game\audio\audio-20250928T035858Z-1-001\audio\幕2\2.6.ogg"
        villager "你……你想幹嘛，別……別燒了我們，我們只是想活著。"
        hide wv-pawn
        show bv-pawn at right
        voice "game\audio\audio-20250928T035858Z-1-001\audio\幕2\2.7.ogg"
        villager "留一點情面吧，別這樣"
        voice "game\audio\audio-20250928T035858Z-1-001\audio\幕2\2.8.ogg"
        bPawn "他們會怎麼樣？"
        hide b-pawnwithtorch
        hide chess-player
        hide bv-pawn
        scene bg-fire with vpunch
        scene bg-firevillage with vpunch
        show b-pawn at left
        show chess-player at right
        voice "game\audio\audio-20250928T035858Z-1-001\audio\幕2\2.9.ogg"
        chessPlayer "他們會成為你的資源。拿起他們，讓夜更重。"
        voice "game\audio\audio-20250928T035858Z-1-001\audio\幕2\2.10.ogg"
        bPawn "我還在正確的那條路上嗎？"
        voice "game\audio\audio-20250928T035858Z-1-001\audio\幕2\2.11.ogg"
        chessPlayer "是的，別問了，跟著我你永遠是對的，你的目標只有一個，拯救王國，其他的損失都是暫時的，是必要的。"
        voice "game\audio\audio-20250928T035858Z-1-001\audio\幕2\2.12.ogg"
        bPawn "是的，我是對的，這是必須的。"
        
        menu:
            "撿拾屍體(木炭)"

            "撿拾":
                jump section1_1
            "抵死不從":
                jump section2_1
    
    label scene3:
        scene bg-jungle with wipeleft
        hide chess-player
        show b-pawn at left 
        show b-knight at right
        
        bKnight "站住。這條路不屬於你。"
        bPawn "我必須要過去，我有屬於我必須做的事。"
        bKnight "哼!每個闖入者都說同樣的話。可...你看起來不像尋常的闖入者。"
        bPawn "我不是閒人。"
        bKnight "那就讓實力證明吧。"
        "騎士舉劍，金屬摩擦聲響絕於耳"
        bPawn "喝！"
        bKnight "用力些，年輕人。"
        bPawn "我不會讓你擋住，我必須要過去。"
        bKnight "你要的是熱血，還是盲從？"
        bPawn "兩者都可以，只要能達成我的目標，過程並不重要。"
        bKnight "別讓情緒牽你走。"
        bPawn "情緒就是武器，是我手中的劍！"
        bKnight "那就讓它燒盡你。"
        bPawn "這只是你的迴光返照罷了"
        bKnight "我承認我累了，我也只是個守門者……只是做我的職責。"
        
        menu:
            "我...我要原諒他嗎?真的?(內心)"
            
            "原諒":
                jump section1_2
            "刺殺":
                jump section2_2
        
    label scene4:  
        hide b-knight
        hide b-pawn
        "他們說戰爭是秩序的校準器，說要有人倒下才能讓棋盤恢復平衡。"
        "我看見白色的士兵跪在泥濘中，抬頭時眼裡還有母親的影子。"
        "黑色的騎士以無表情的速度橫掃過去，他們的盔甲反射著別人的希望。"
        "每一次推動，每一次抵擋，都像有人在暗處翻動我們的命運頁面。"
        "我們學會用短促的口令把恐懼藏起，把名字換成編號。"
        "戰場上有一聲聲微弱的呼救混入金屬與硝煙，有人勉強發出一句笑話，像是要把恐懼包起來。"
        "戰爭教會我兩樣事：如何在煙中尋找腳步，如何在沉默裡數回憶。"
        "當硝煙散去，留下的是灰與一塊塊被翻轉的棋子。有人把它們撿起當作徽章，有人把它們埋回地裡當作罪。"
        "那次戰爭沒有勝者，只有不同方式的倖存與不同程度的遺忘。"
    label scene5:
        show b-king at right
        show b-pawn at left

        bKing "你……"
        bKing "那日的白兵？"
        bKing "不!你不是你身上的黑…… 顏色不一樣。"
        bKing "那晚，我看見白兵刺皇后。你...看起來不像他。"
        bKing "這世界曾由執棋手擺布，神權離去後，王權崛起，棋格撕裂成兩邊。我記得皇后的最後一道光，像被撕開的歌。皇冠碎片散在風裡。"
        chessPlayer "別聽他的故事。他會誘你相信虛構，別被軟話迷惑。"
        bKing "把黑炭交出來，小兵。我的身子已冷，物事換取話語——交出來，或我便沒耐心聽你的謊言。"
        # abstract
        bPawn "我帶來的是貨幣，不是謊言。黑炭能暖你，但我要知道碎片在哪裡。"
        bKing "誠意如何證明？"
        bPawn "點在你懷裡，讓你感受。換一句真話，或一個真實位置。"
        chessPlayer "誇示信任或摘取真相 —— 快做選擇。"

        menu:
            "真心相信國王":
                jump scene4_section1
                # 真心相信國王，交換碎片
            "假意相信國王":
                jump scene4_section2
                # 假意相信國王，偷取碎片
            "直接殺掉國王":
                jump scene4_section3
                # 直接殺害國王

    label scene6:
        scene bg-altar with  wipeleft
        show b-pawn at left
        "玻璃破碎的光線斜射。低頻鐘聲與回音常駐。"
        show b-bishop at right
        bBishoop "你帶來了亂世的火焰，螻蟻。你認為以血能重建秩序？" 
        bPawn "秩序不是用幹話維持的。"
        bBishoop "那就讓聖律決斷你的心吧哈哈哈！"
        bBishoop "膽量不足，才會用盔甲遮蔽靈魂。"
        "勇者使出了渾身解數，卻也不敵主教的魔法穿透攻擊"
        bBishoop "你的憤怒像未煉的鐵。"
        "勇者抓到了一絲生機，在魔法攻擊詠唱間隙，衝向主教"
        bPawn "喝！"
        bPawn "我不再是未經鍛造的棋子！"
        "主教被擊倒在地，魔法消散，空氣中只剩詠唱的回音"
        bBishoop "若你真懂得自由，就放下那份責任。"
        chessPlayer "不要放過他。(冰冷的)"

        menu:
            "我...我要原諒他嗎?真的?(內心)"
            "原諒":
                jump scene6_section1
                # 原諒主教
            "刺殺":
                jump scene6_section2
                # 刺殺主教

    label scene7:
        scene bg-palacewiththrone with  dissolve
        hide b-bishop
        show w-pawn at center
        show b-qween at left
        "城裡的鐘聲像斷裂的節拍，一敲一敲釘著夜。"
        "我跟在她後頭，像皇后高貴的影子。"
        "皇后站在光圈裡，王冠亮得像違規的星辰。"
        "那時我以為我的刀會帶回秩序，我以為結束一個人就能開始別的事。"
        "刀靠近時，時間細成砂。她說不出話來，眼神像冬天的湖。"
        "我插進去的不是她的身體，是一段被安排好的故事。"
        "刀拔出來，帶著一點光，還有我手中不屬於我的熱。"
        jump scene8
    label scene8:
        scene bg-treesandclouds with fade
        show b-pawn at left
        show general at right
        general "呀？一顆走錯格子的兵，怎麼跑到這條路上了。"
        bPawn "我尋路。"
        general "缺的不是路，是人如果會下棋，棋路是自己走出來的。你帶來什麼？"
        "主角遞上那些屍體"
        general "黑炭嘛，我見過它換過糧也換過夢。但我可不缺那些點點炭，下局棋，勝者得真相。(眼神一亮，點頭)"
        bPawn "下局棋，告訴我你知道的。"
        general "好。勝者可問一個問題，小兵，棋不可偷，路不可背。你若偉反我的規則，別怪我拔刀。"
        hide general
        hide b-pawn
        scene bg-mate with blinds
        "我們在一片空地上對弈，風聲像低語，雲影像棋子。"
        
        menu:
            "一步將死我該怎麼走？"
            "主教 b8 to c7":
                jump mate_lose 
            
            "其他":
                menu:
                    "小兵 a7 to a8 升變皇后":
                        jump mate_lose
                    "小兵 a7 to a8 升變騎士":
                        jump mate_win
                    "小兵 a7 to a8 升變城堡":
                        jump mate_lose
                    "小兵 a7 to a8 升變主教":
                        jump mate_lose

    label scene9:
        scene outsidepalace with fade
        show b-pawn at right with moveinright
        "入侵者！前方不得越線！(來自遠處的哨兵聲)"
        bPawn "讓路！！我必須得要開那道門！"
        show b-rook at left with moveinleft
        bRook "小兵到黑牆前，以為能以螳臂之力推動石門。"
        chessPlayer "別分心...專注於你的目標。"
        bRook "鋼鐵步伐割碎夜色，你以為暴力能改寫秩序？"
        bPawn "秩序不該被鐵鎖鎖住。"
        "主角堅定的握著鐵劍，寒光反射在他的臉上"
        bRook "那就用你的刀，讓我們看看你還能有多堅定。"
        "主角拔劍衝向黑城堡，金屬摩擦聲在夜裡格外清晰"
        bPawn "退後！"
        "黑城堡用盡全力抵擋"
        bRook "用怒填胸，終將只剩灰燼！"
        "數回合近戰短衝突，命中身上的鏗鏘聲交錯。"
        "主角把城堡打暈在地後，拉動暴露的拉桿"
        bRook "你以為斷裂就是自由？那只是另一種空洞！！！"
        bRook "代價……代價會刻在你手上……別忘……"
        "突然 Rook 以最後的力量撲向主角，猛地一推"
        "主角失去平衡，跌入護城河中"
        "石板滑落、衣物拍打空氣聲、水聲初響"
        chessPlayer "回來……你不可離開棋盤——"
        jump scene10

    label scene10:
        scene bg-village with fade
        show w-pawn at left
        "你從水中爬起，衣服濕透，寒意從骨頭竄起。"
        show bv-pawn at center
        villager "你沒事吧？你從河裡撈起來的。"
        show wv-pawn at right
        villager "等等，他的身上——白的痕跡！"
        "當黑色污漬被擦去一塊，主角眼中出現片段記憶閃回"
        bPawn "我……曾經是白嗎？"
        villager "是白的。你別怕，我們救你了。"
        bPawn "我……我要繼續。"
        "村婦幫主角站起，扶著他"
        "村婦：你看起來很虛弱，先休息吧。"
        bPawn "不，我必須繼續。"
        "主角頭也不回的走向城堡"
        hide bv-pawn
        hide wv-pawn
        hide w-pawn
        jump scene11

    label scene11:
        scene bg-palacewiththrone with fade
        "王座前坐著虛弱的黑皇后，王冠缺失。光線斑駁，主角步入，那把劍仍帶泥漬與硝煙味。"
        show w-pawn at left
        show b-qween at center
        bQween "你終於來了，白兵；你的臉上還有昨日的灰。"
        bPawn "你還活著。王冠在哪裡？"
        bQween "我失去了它，失去光，也失去理由。碎片散了，規則撕裂，誰要它誰便拿到話語權。"

        menu:
            "做出選擇(會影響結局)"
            "把皇冠還回皇后頭上":
                jump god_end
            "在皇后倒下後選擇自己戴上王冠":
                jump king_end
            "將皇冠摔在地上，摧毀皇冠，拒絕王權":
                jump ture_end
                
                

    # 遊戲結束。

    return

    label section1_1:
        bPawn "我帶回來了。"
        chessPlayer "很好。這就是溫度的代價。"
        jump section1_3
    label section2_1:
        voice "game\audio\audio-20250928T035858Z-1-001\audio\幕2\2.1.ogg"
        chessPlayer "我說，去拿回來！！"
        jump section1_1



    label section1_2:
        bPawn "我……不想再做更多殺戮。"
        bPawn "回去吧...至少……回去活著。"
        bKnight "或許……我也想。"
        "騎士刺入你的背部，刺擊聲短促而乾淨。"
        bPawn "你……"
        jump scene3_die
    
    label section2_2:
        bKnight "你還沒看懂自己要的東西。"
        bPawn "我要結束這一切！"
        bKnight "也許…你會後悔。"
        bPawn "後悔是奢侈，而在這緊湊的責任中，輪不到我後悔。"
        "你拔出了騎士墜落的碎片"
        chessPlayer "很好。把那個帶走。"
        jump scene4
    
    label section1_3:
        hide chess-player
        show wv-pawn at right
        villager "記得……我們也是人……"
        hide wv-pawn
        show chess-player at right
        chessPlayer "別想那些。去完成下一步。"
        jump scene3

    label scene3_die:
        "暈眩..."
        jump scene3

    
    label scene4_section1:
        show b-pawn at center
        show b-king at right
        "你點燃了黑炭，將火輕靠國王胸前"
        bPawn "請，陛下。讓炭給你溫度。"
        bKing "哈……久違了。好 —— 橋北那口木箱，貼有半張棋格紋，裡面藏了一片。"
        # need a new audio here
        bPawn "城北橋下，半棋格紋..."
        "黑國王給了你一枚破碎的徽章"
        bKing "帶去吧，別讓它成枷。"
        show chess-player at left
        chessPlayer "很好。走吧。"
        jump scene6

        "你獲得了真實的位置線索，國王成為未來可靠情報來源，與之建立短暫盟友關係"
    label scene4_section2:
        show b-pawn at center
        show b-king at right
        bPawn "把手伸過來，我幫你取暖。"
        "你趁機靠近檢視國王身旁匣子"
        bKing "點亮我的暖，我便說出碎片所處。"
        show chess-player at left
        chessPlayer "假裝信任，拿到實物。不要讓同情擋路。"
        "你迅速取走匣內的物品"
        bPawn "你身後碑文寫的地方，我會去看——"
        bKing "你 —— 偷我的東西！"
        bPawn "世界需要那碎片，不是你的救贖。"
        chessPlayer "很好，帶走你需要的。"
        jump scene6

    label scene4_section3:
        show b-pawn at center
        show b-king at right
        bPawn "沒有交換，只有路。"
        "你出手殺害了國王"
        show chess-player at left
        chessPlayer "不猶豫，取回需要的一切。"
        "你拔走國王旁的物件"
        bKing "若我死了 記得..你也曾被牽動……"
        bPawn "我記得。"
        chessPlayer "很好。把一切帶回。"
        jump scene6

    label scene6_section1:
        bPawn "我……不想再殺了。"
        bBishoop "你選擇了饒恕，一個鮮有人敢選的舉動。"
        bBishoop "跟我來。神權能給你一個位置。原諒不是軟弱，它是另一種掌權。"
        "黑主教把一個包裹遞給主角，包裹內藏神權徽章。"
        bBishoop "帶著它，走上我們的路。你會學到如何讓秩序服從你的聲音。"
        jump scene7

    label scene6_section2:
        bPawn "這是我的路。"
        "你殺害了主教"
        bBishoop "若你走這條路，記得你曾有選擇。"
        bPawn "選擇早就已經結束。"
        bBishoop "願你不被自己的影子吞噬。"
        jump scene7

    label mate_win:
        general "你贏了。"
        bPawn "我贏了嗎？"
        general "是的。你贏了。"  
        general "我說過，勝者可問一個問題。"
        bPawn "你究竟是誰?"
        general "看是對誰來說吧"
        general "對你來說我可能是個旅行者"
        general "對皇后來說我只是螻蟻般的異鄉人"
        general "對世界來說，我只是一陣吹過的風罷了"
        bPawn "再見了我的朋友"
        jump scene9

    label mate_lose:
        general "你輸了。"
        bPawn "我輸了嗎？"
        general "是的。你輸了。"  
        general "看來緣分就到這裡了"
        general "再見了,mio amigo"
        "它像一陣風般的，消失在雲中"
        jump scene9
    label god_end:
        show b-qween at center
        show w-pawn at left
        show chess-player at right
        chessPlayer "把位置讓開。"
        chessPlayer "你再也沒有價值了。"
        bQween "回位。讓規則自己呼吸。"
        bPawn "你在說什麼？我不是你的棋子。"
        bPawn "你從未不是棋子。別自欺。你只是走在該走的格子上。"
        bPawn "一定還有別的方法"
        chessPlayer "方法只是名詞。權力是命令。坐下！！！"
        chessPlayer "接受你的位置，或被剝離你的名字。"
        hide chess-player
        hide w-pawn 
        hide b-qween
        play sound "game\audio\g11 (1).ogg"
        realplayer "欸你剛偷動我的棋喔，真的有夠無聊的"
        
        jump ending

    label king_end:
        hide w-pawn
        scene bg-palacewiththrone with fade
        show b-qween at left
        "群臣（齊聲，恭敬）：「萬歲，黑皇后萬歲，新的黑皇后萬歲」"
        show w-pawn at right
        wPawn "為了她。"
        "白小兵自背後迅速出手，一把匕首刺入主角背側"
        bPawn "嘶——！"
        "白小兵刺完後馬上退開"
        wPawn "權力會吞掉每一個願意戴它的人。（在退開的瞬間）"
        "王座上的光碎裂，王冠發出金屬斷裂的尖銳聲，碎片如黑曜散落"
        "白小兵（被推著，面不改色）：「我不是刺客，只是還一筆債。」"
        "黑衛兵乙（押解）：「亂民的話不值一聽，交由主子裁決。」"
        "守將（冷笑，命令）：「把他綁上木索，下放河中流放。讓水帶走他的名字。」"
        "白小兵被押上小舟或繫於浮木，河水把他帶向荒郊，身影逐漸消失在濃霧中"
        "皇冠散作碎片，故事再度流轉。誰拾起，誰便寫下下一回合。"
        jump ending

    label ture_end:
        "王冠像一個裝滿誓約的鐘罐，戴上去就是一種契約。今天我把它碎了。"
        "石與金屑在腳下叮噹，碎片像散落的承諾，誰想撿便得付出名字。"
        "執棋手的低語在我耳邊嘗試收回秩序，但聲音被裂縫吞沒，變成一條沒力的回聲。"
        "我看見過去的自己在殿裡穿行，按著命令走每一步，臉上有別人的名。如今我拖走那頂冠，帶著它的影子走進沒有階梯的路。"
        "城牆倒影在碎片裡變形，人民的呼聲像潮退後留下的殘響。誰該被記得，誰該被忘，這一刻全交給了風。"
        "我站在空的棋盤上，把最後一片光吹滅。光滅後是一片無色，甚至連名字都不想再回來。"
        "回歸不是結束的屍語，而是把所有名號、權柄和懺悔還回給不存在的天空。"
        "於是我走向虛無，腳步沒有回音，世界在我背後緩緩合攏，像一扇關上的門，無人記得門外曾有燈光。"
        jump ending

    label ending:
        hide bQween
        hide w-pawn
        "真的很感謝你的遊玩"
        "我和我的兩個夥伴昨天只睡了共1個小時吧"
        "本來想要做平台跳躍的(像我最愛的空洞騎士)"
        "但時間不夠了"
        "希望你喜歡這個故事"
        "如果你喜歡的話"
        "可以分享給你的朋友"
        "或是在itch.io上給我們一個好評"
        "這對我們來說是很大的鼓勵"
        "我們會繼續努力做出更好的遊戲"
        menu:
            "你想看完整劇情嗎?"
            "想":
                "好的，讓我來告訴你完整的故事"
                "這個故事的靈感來自於我對於神權和王權的看法"
                "一個從神權（黑白執棋手）到自我意識與王權，神又想掌權的時代"
                "棋手(神權)離開了西洋棋世界(下到一半不下了)，神權離開了西洋棋世界，成為黑白兩王權的戰爭，最後黑棋戰勝了白棋，白色棋種成為下等公民，苟活在黑色領地"
                "主角（白）刺殺黑皇后，皇后沉睡，皇冠被破壞，碎片四散各地並被抓到，而流放。"
                "在這之後棋手選中了他，以黑化做為控制的象徵"
                "主角是一隻沉睡的小兵(黑)，甦醒後聽到執棋手（神權）的聲音（但主角不知道他是棋手），說服兵去所謂的拯救世界，把四散各地的皇冠碎片組成皇冠，還給皇后"
                "因為神想要重新掌權"
                "主角通過重重冒險，並誤殺平民（這個時候棋手會跟他說這是必要的損害）"
                "遇到了騎士，打敗騎士之後，可以選擇原諒他或是殺死，原諒他你會被騎士捅一刀失憶回到一開始的場景，殺了他後會昏倒進入一段回憶。"
                "後來遇到npc（逃亡的黑國王），他會跟你講一些他知道的背景故事，但棋手會跟你說他講的都是假的，然後你可以選擇相信npc或相信棋手"
                "然後會跟主教打架，一樣打贏了可以選擇原諒或是殺害，接下來昏倒進入一段回憶，回憶裡是刺殺皇后"
                "接下來打敗城堡(殺了他後會昏倒進入一段回憶，回憶裡是白小兵)，開城門，然後他會不小心掉入護城河（在這個時候他會跟棋手斷連），被居民撈起來之後他身上的污點會被洗掉會發現他自己其實是一個白小兵，"
                "最後進入城堡會發現一個沒有皇冠且虛弱的黑皇后，他打敗後可以選擇把皇冠帶回皇后身上（神權線）或是自己帶上（王權線）"
                "神權線:棋手控制黑皇后，並告訴主角說你再也沒有價值，黑皇后坐回王位，棋手再次掌權，回到現實後，這時一個棋手走過來說：「你剛是不是偷移我棋阿，靠杯｣"
                "王權線:帶上皇冠后成為黑皇后並坐上王位，這時一隻白色的小兵出現，成為下一個主角，偷偷從背後刺殺主角，白小兵刺殺主角後，主角沉睡，皇冠被破壞，碎片四散各地，白小兵被衛兵(黑)抓住，被流放到河裡，沖到荒郊"
                "真結局:毀掉皇冠，回歸虛無"
                "這就是這個遊戲的故事"
                "希望你喜歡這個故事"
            "不想":
                "沒關係，謝謝你的遊玩"
        return