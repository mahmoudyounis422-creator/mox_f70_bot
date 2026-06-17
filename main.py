# -*- coding: utf-8 -*-
"""
F70 Telegram Entertainment Bot
Built with Pyrogram (v2)

This script was dynamically generated via the F70 Bot Builder platform.
All questions, configurations, and game presets have been exported to this file.
"""

import random
import logging
from pyrogram import Client, filters
from pyrogram.types import (
    Message, 
    InlineKeyboardMarkup, 
    InlineKeyboardButton, 
    CallbackQuery
)

# ----------------------------------------------------------------------------
# 1. SETUP LOGGING & BOT CONFIDENCES
# ----------------------------------------------------------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("F70Bot")

# --- PLACE YOUR TELEGRAM API AND TOKEN CREDENTIALS HERE ---
API_ID = 32026362           # Get this from https://my.telegram.org
API_HASH = "a63fa8424a52c9ff4b58a26ae2dc0135 "  # Get this from https://my.telegram.org
BOT_TOKEN = "8648077122:AAH7Zw6tiDzYXtUl-rmwDJ5afGoGcwX8XVs" # Get this from @BotFather

# Bot Identity & Links
DEV_LINK = "https://t.me/X_f70"
CHAN_LINK = "https://t.me/VOID_F70"
BOT_USERNAME = "F70Bot"

# Custom Welcome Message for new groups configured via builder
GROUP_WELCOME_TEXT = "مرحباً بكم يا شباب في جروبكم الجميل! 🥳✨\nأنا بوت الألعاب الترفيهي المتكامل **F70**.\n\nروابط الدعم والمطور:\n• المطور الغالي: [X_f70]({DEV_LINK})\n• قناة البوت: [VOID_F70]({CHAN_LINK})\n\nيمكنكم تشغيل أي لعبة من الأزرار التفاعلية بالأسفل 👇:".replace("{DEV_LINK}", DEV_LINK).replace("{CHAN_LINK}", CHAN_LINK)

# Initialize Pyrogram client
app = Client(
    "f70_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

# ----------------------------------------------------------------------------
# 2. DATA LISTS FOR GAMES (Modifiable & Expandable)
# ----------------------------------------------------------------------------

# 1. صراحة (Sarabah - Truth Questions)
SARAHAN_QUESTIONS = [
    "هل يمكنك مسامحة شخص خان ثقتك يوماً ما؟",
    "ما هي العادة التي تتمنى التخلص منها فوراً؟",
    "لو كان بإمكانك تغيير شيء واحد في ماضيك، ماذا سيكون؟",
    "ما هو الخطأ الأكبر الذي تعلمت منه درساً قاسياً؟",
    "صفة في شخصيتك تكرهها وتتمنى تغييرها؟",
    "متى كانت آخر مرة بكيت فيها ولماذا؟",
    "هل تؤمن بالحب من أول نظرة؟",
    "من هو الشخص الذي تلجأ إليه دائماً عندما تضيق بك الدنيا؟",
    "ما هو الحلم الكبير الذي تسعى لتحقيقه بكل جوارحك؟",
    "هل تختار المال، الشهرة، أم راحة البال؟"
]

# 2. كت (Cut - Situations / Confessions)
CUT_PROMPTS = [
    "اكتب شيئاً غريباً تفعله عندما تكون بمفردك تماماً.",
    "هل تعتقد أن الصداقة الحقيقية تدوم طوال العمر؟ شاركنا رأيك.",
    "لو أتيحت لك فرصة السفر لبلد واحد مجاناً الآن، أين تذهب؟",
    "اذكر اسم شخص غير حياتك للأفضل.",
    "كلمة توجّهها لنسختك التي كانت قبل خمس سنوات من الآن.",
    "رسالة لشخص ما بدون ذكر اسمه.",
    "اعتراف جريء جداً لم تقله لأحد من قبل.",
    "ما هو الطعام القديم أو الغريب الذي تحبه ولا يفهمه غيرك؟",
    "آخر شخص قمت بالبحث عنه في وسائل التواصل الاجتماعي؟",
    "موقف محرج حصل لك وما زلت تضحك كلما تذكرته."
]

# 3. اسألني (Ask Me - General/Intellectual Questions)
ASK_QUESTIONS = [
    "ما هو أكثر اكتشاف علمي أو تقني أثار إعجابك وتظن أنه غير العالم؟",
    "ما الذي يجعل اليوم يوماً ممتازاً بالنسبة لك؟",
    "لو عُرض عليك العيش في كوكب آخر مأهول، هل ستوافق وتترك الأرض؟",
    "ما هو التحدي الأكبر الذي يواجه الجيل الحالي برأيك؟",
    "لو كنت تستطيع قراءة أفكار الآخرين لمدة ساعة واحدة، من تختار لتقرأ عقله؟",
    "إذا كُتبت عن حياتك قصة أو تم تصوير فيلم، ماذا سيكون العنوان المناسب لها؟",
    "ما هو الشيء البسيط جداً الذي يجعلك سعيداً ويبهج قلبك؟",
    "كيف تتعامل مع الضغوطات اليومية لتستعيد سلامك الداخلي؟",
    "ما هي المهارة التي تحلم بتعلمها في بضعة أيام لو كان ذلك ممكناً؟",
    "ما هو العمل الفني أو الكتاب الذي غير نظرتك بالكامل للحياة؟"
]

# 4. فكك (Unscramble Arabic Words)
UNSCRAMBLE_WORDS = [
    {"scrambled": "ت ك ا ب", "original": "كتاب"},
    {"scrambled": "س ي ا ر ة", "original": "سيارة"},
    {"scrambled": "م د ر س ة", "original": "مدرسة"},
    {"scrambled": "هـ ا ت ف", "original": "هاتف"},
    {"scrambled": "ق م ر", "original": "قمر"},
    {"scrambled": "ح ا س و ب", "original": "حاسوب"},
    {"scrambled": "م ف ت ا ح", "original": "مفتاح"},
    {"scrambled": "ت ل ف ز ي و ن", "original": "تلفزيون"},
    {"scrambled": "ط ي ا ر ة", "original": "طيارة"},
    {"scrambled": "ف ن ج ا ن", "original": "فنجان"}
]

# 5. أعلام (Flags Game List)
FLAGS_LIST = [
    {
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/f/fe/Flag_of_Egypt.svg/800px-Flag_of_Egypt.svg.png",
        "answer": "مصر"
    },
    {
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0d/Flag_of_Saudi_Arabia.svg/800px-Flag_of_Saudi_Arabia.svg.png",
        "answer": "السعودية"
    },
    {
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/1a/Flag_of_Argentina.svg/800px-Flag_of_Argentina.svg.png",
        "answer": "الأرجنتين"
    },
    {
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c3/Flag_of_France.svg/800px-Flag_of_France.svg.png",
        "answer": "فرنسا"
    },
    {
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/ba/Flag_of_Germany.svg/800px-Flag_of_Germany.svg.png",
        "answer": "ألمانيا"
    },
    {
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5c/Flag_of_the_Kingdom_of_Morocco.svg/800px-Flag_of_the_Kingdom_of_Morocco.svg.png",
        "answer": "المغرب"
    },
    {
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/05/Flag_of_Brazil.svg/800px-Flag_of_Brazil.svg.png",
        "answer": "البرازيل"
    },
    {
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/41/Flag_of_Austria.svg/800px-Flag_of_Austria.svg.png",
        "answer": "النمسا"
    }
]

# 6. لاعيبه كوره (Footballers Game List)
FOOTBALLERS_LIST = [
    {
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8c/Cristiano_Ronaldo_2018.jpg/250px-Cristiano_Ronaldo_2018.jpg",
        "answer": "رونالدو"
    },
    {
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b4/Lionel-Messi-Argentina-2022-FIFA-World-Cup_%28cropped%29.jpg/250px-Lionel-Messi-Argentina-2022-FIFA-World-Cup_%28cropped%29.jpg",
        "answer": "ميسي"
    },
    {
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c1/Mohamed_Salah_2018.jpg/250px-Mohamed_Salah_2018.jpg",
        "answer": "صلاح"
    },
    {
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a6/Neymar_Jr_at_training_camp_with_Brazil_national_football_team_at_Russia_25_June_2018_%28cropped%29.jpg/250px-Neymar_Jr_at_training_camp_with_Brazil_national_football_team_at_Russia_25_June_2018_%28cropped%29.jpg",
        "answer": "نيمار"
    },
    {
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b3/Kylian_Mbapp%C3%A9_Russia_2018.jpg/250px-Kylian_Mbapp%C3%A9_Russia_2018.jpg",
        "answer": "مبابي"
    },
    {
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/02/Karim_Benzema_2019.jpg/250px-Karim_Benzema_2019.jpg",
        "answer": "بنزيمة"
    }
]

# ----------------------------------------------------------------------------
# 3. GAME STATE MANAGERS
# ----------------------------------------------------------------------------
game_sessions = {}

# XO active games
xo_sessions = {}

# ----------------------------------------------------------------------------
# 4. KEYBOARD HELPER LAYOUTS
# ----------------------------------------------------------------------------
def get_main_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("💬 صراحة", callback_data="play_sarahah"),
            InlineKeyboardButton("✂️ كت تويت", callback_data="play_cut")
        ],
        [
            InlineKeyboardButton("❓ اسألني", callback_data="play_ask"),
            InlineKeyboardButton("🧩 فكك كلمة", callback_data="play_unscramble")
        ],
        [
            InlineKeyboardButton("🎮 لعبة XO", callback_data="play_xo"),
            InlineKeyboardButton("🐰 قط وأرنب", callback_data="play_cat_rabbit")
        ],
        [
            InlineKeyboardButton("🏳️ خمن العلم", callback_data="play_flags"),
            InlineKeyboardButton("⚽ لاعب كورة", callback_data="play_footballer")
        ],
        [
            InlineKeyboardButton("👨‍💻 المطور", url=DEV_LINK),
            InlineKeyboardButton("📢 القناة الرسمية", url=CHAN_LINK)
        ]
    ])

def get_game_control_keyboard(game_type: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🔄 سؤال آخر", callback_data=f"play_{game_type}"),
            InlineKeyboardButton("❌ إغلاق", callback_data="close_game")
        ]
    ])


# ----------------------------------------------------------------------------
# 5. START & GREETINGS HANDLERS
# ----------------------------------------------------------------------------

async def send_welcome_with_photo(client: Client, chat_id: int, text: str, reply_markup, target_user_id: int = None, is_group_welcome: bool = False):
    """
    Attempts to fetch a profile photo and send it with the text caption.
    If target_user_id is provided, tries to get that user's profile photo first.
    Otherwise fetches the bot's own profile photo.
    Falls back to normal text if no photos found or on error.
    """
    try:
        photo_id = None
        
        # 1. Try to fetch the target user's profile photo if requested
        if target_user_id:
            try:
                async for photo in client.get_chat_photos(target_user_id, limit=1):
                    photo_id = photo.file_id
                    break
            except Exception as ex:
                logger.debug(f"Could not fetch target user {target_user_id} photo: {ex}")

        # 2. If no photo retrieved, fetch the bot's own profile picture
        if not photo_id:
            try:
                me = await client.get_me()
                async for photo in client.get_chat_photos(me.id, limit=1):
                    photo_id = photo.file_id
                    break
            except Exception as ex:
                logger.debug(f"Could not fetch bot photo: {ex}")

        # 3. If we have a photo, send it with the welcome caption and buttons
        if photo_id:
            await client.send_photo(
                chat_id=chat_id,
                photo=photo_id,
                caption=text,
                reply_markup=reply_markup
            )
            return True
    except Exception as e:
        logger.error(f"Error in send_welcome_with_photo: {e}")

    # Fallback: Send normal text message
    await client.send_message(
        chat_id=chat_id,
        text=text,
        reply_markup=reply_markup,
        disable_web_page_preview=True
    )
    return False


@app.on_message(filters.command("start") & filters.private)
async def start_private_handler(client: Client, message: Message):
    welcome_text = (
        f"أهلاً بك يا {message.from_user.mention} في بوت **F70** الترفيهي الممتع! 🎮✨\n\n"
        f"هنا يمكنك الاستمتاع بمجموعة رائعة من الألعاب التفاعلية الفردية والجماعية.\n\n"
        f"📜 **روابط هامة:**\n"
        f"• مطور البوت: [تليجرام المطور]({DEV_LINK})\n"
        f"• قناتنا الرسمية: [قناة F70]({CHAN_LINK})\n\n"
        f"اختر اللعبة المفضلة لديك من القائمة أدناه للبدء فوراً 👇:"
    )
    await send_welcome_with_photo(
        client=client,
        chat_id=message.chat.id,
        text=welcome_text,
        reply_markup=get_main_keyboard(),
        target_user_id=message.from_user.id
    )

@app.on_message(filters.command("start") & filters.group)
async def start_group_handler(client: Client, message: Message):
    await send_welcome_with_photo(
        client=client,
        chat_id=message.chat.id,
        text=GROUP_WELCOME_TEXT,
        reply_markup=get_main_keyboard()
    )

@app.on_message(filters.new_chat_members)
async def service_join_handler(client: Client, message: Message):
    if message.new_chat_members:
        try:
            me = await client.get_me()
            for member in message.new_chat_members:
                if member.id == me.id:
                    await send_welcome_with_photo(
                        client=client,
                        chat_id=message.chat.id,
                        text=GROUP_WELCOME_TEXT,
                        reply_markup=get_main_keyboard()
                    )
                else:
                    user_mention = member.mention
                    add_text = (
                        f"👋 **مرحباً بك يا {user_mention} في جروبنا الجميل!**\n"
                        f"لقد تم إضافتك بنجاح ومشاركتك معنا بمجموعتنا السعيدة 🥳💫\n\n"
                        f"🤖 أنا بوت الألعاب والترفيه **F70** الممتع!\n"
                        f"يمكنك بدء اللعب فوراً بكتابة الكلمة السحرية (كازان) أو كتابة اسم أي لعبة مباشرة (مثل: ارنب، قطة، صراحة) بالشات! 🔥🎮"
                    )
                    await send_welcome_with_photo(
                        client=client,
                        chat_id=message.chat.id,
                        text=add_text,
                        reply_markup=get_main_keyboard(),
                        target_user_id=member.id
                    )
        except Exception as e:
            logger.error(f"Error in service_join_handler: {e}")


# ----------------------------------------------------------------------------
# 6. CALLBACK QUERIES - GAME SELECTOR & ACTIONS
# ----------------------------------------------------------------------------

@app.on_callback_query()
async def callback_handler(client: Client, query: CallbackQuery):
    chat_id = query.message.chat.id
    user_id = query.from_user.id
    user_mention = query.from_user.mention
    data = query.data

    logger.info(f"Callback received: {data} from {user_id} in {chat_id}")
    await query.answer()

    if data == "close_game":
        if chat_id in game_sessions:
            del game_sessions[chat_id]
        if chat_id in xo_sessions:
            del xo_sessions[chat_id]
        try:
            await query.message.edit_text(
                text="تم إغلاق اللعبة بنجاح ✨\nاختر لعبة أخرى من القائمة أدناه للعب مجدداً مباشرة 👇:",
                reply_markup=get_main_keyboard(),
                disable_web_page_preview=True
            )
        except Exception:
            try:
                await query.message.edit_caption(
                    caption="تم إغلاق اللعبة بنجاح ✨\nاختر لعبة أخرى من القائمة أدناه للعب مجدداً مباشرة 👇:",
                    reply_markup=get_main_keyboard()
                )
            except Exception:
                try:
                    await query.message.delete()
                except:
                    pass
                await client.send_message(
                    chat_id=chat_id,
                    text="تم إغلاق اللعبة بنجاح ✨\nاختر لعبة أخرى من القائمة أدناه للعب مجدداً مباشرة 👇:",
                    reply_markup=get_main_keyboard()
                )
        return

    # Game: صراحة
    if data == "play_sarahah":
        question = random.choice(SARAHAN_QUESTIONS)
        msg_text = (
            f"🎯 **لعبة صراحة الساخنة:**\n\n"
            f"« {question} »\n\n"
            f"المستلم: {user_mention}\n"
            f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
            f"📢 [قناة F70]({CHAN_LINK}) | 👨‍💻 [المطور]({DEV_LINK})"
        )
        await query.message.edit_text(
            text=msg_text,
            reply_markup=get_game_control_keyboard("sarahah"),
            disable_web_page_preview=True
        )

    # Game: كت
    elif data == "play_cut":
        prompt = random.choice(CUT_PROMPTS)
        msg_text = (
            f"✂️ **تحدي كت تويت المشوق:**\n\n"
            f"« {prompt} »\n\n"
            f"المستهدف: {user_mention}\n"
            f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
            f"📢 [قناة F70]({CHAN_LINK}) | 👨‍💻 [المطور]({DEV_LINK})"
        )
        await query.message.edit_text(
            text=msg_text,
            reply_markup=get_game_control_keyboard("cut"),
            disable_web_page_preview=True
        )

    # Game: اسألني
    elif data == "play_ask":
        question = random.choice(ASK_QUESTIONS)
        msg_text = (
            f"❓ **لعبة اسألني الفكرية:**\n\n"
            f"« {question} »\n\n"
            f"السائل: بوت F70 🤖\n"
            f"المجيب: {user_mention}\n"
            f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
            f"📢 [قناة F70]({CHAN_LINK}) | 👨‍💻 [المطور]({DEV_LINK})"
        )
        await query.message.edit_text(
            text=msg_text,
            reply_markup=get_game_control_keyboard("ask"),
            disable_web_page_preview=True
        )

    # Game: فكك الكلمة
    elif data == "play_unscramble":
        if chat_id in game_sessions:
            del game_sessions[chat_id]

        word_item = random.choice(UNSCRAMBLE_WORDS)
        game_sessions[chat_id] = {
            "game": "unscramble",
            "answer": word_item["original"]
        }

        prompt_text = (
            f"🧩 **لعبة فكك الكلمة الممتعة:**\n\n"
            f"قم بتجميع الحروف التالية لتكوين الكلمة الصحيحة:\n"
            f"👉 「 `{word_item['scrambled']}` 」\n\n"
            f"💡 **اكتب الحل في الشات مباشرة!**\n"
            f"أسرع شخص يكتب الكلمة بشكل صحيح هو الفائز. 🏆\n"
            f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
            f"📢 [قناة F70]({CHAN_LINK}) | 👨‍💻 [المطور]({DEV_LINK})"
        )

        try:
            await query.message.delete()
        except:
            pass

        await query.message.reply_text(
            text=prompt_text,
            reply_markup=InlineKeyboardMarkup([
                [
                    InlineKeyboardButton("💡 الكلمة التالية", callback_data="play_unscramble"),
                    InlineKeyboardButton("❌ إغلاق", callback_data="close_game")
                ]
            ]),
            disable_web_page_preview=True
        )

    # Game: أعلام
    elif data == "play_flags":
        if chat_id in game_sessions:
            del game_sessions[chat_id]

        flag_item = random.choice(FLAGS_LIST)
        game_sessions[chat_id] = {
            "game": "flags",
            "answer": flag_item["answer"]
        }

        caption_text = (
            f"🏳️ **تحدي تخمين الأعلام الاستباقي:**\n\n"
            f"خمن اسم الدولة صاحبة هذا العلم؟\n"
            f"💡 **اكتب الحل الصحيح في الشات مباشرة!**\n\n"
            f"🏆 أسرع لاعب سيحصل على تحية ورصيد انتصار!\n"
            f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
            f"📢 [قناة F70]({CHAN_LINK}) | 👨‍💻 [المطور]({DEV_LINK})"
        )

        try:
            await query.message.delete()
        except:
            pass

        await app.send_photo(
            chat_id=chat_id,
            photo=flag_item["image"],
            caption=caption_text,
            reply_markup=InlineKeyboardMarkup([
                [
                    InlineKeyboardButton("🏳️ علم آخر", callback_data="play_flags"),
                    InlineKeyboardButton("❌ إغلاق", callback_data="close_game")
                ]
            ])
        )

    # Game: لاعبه كوره
    elif data == "play_footballer":
        if chat_id in game_sessions:
            del game_sessions[chat_id]

        footballer_item = random.choice(FOOTBALLERS_LIST)
        game_sessions[chat_id] = {
            "game": "footballer",
            "answer": footballer_item["answer"]
        }

        caption_text = (
            f"⚽ **تحدي نجوم كرة القدم:**\n\n"
            f"من هو اللاعب الذي تشاهده في هذه الصورة؟\n"
            f"💡 **اكتب الحل في الشات مباشرة!**\n\n"
            f"🏆 دعنا نرى من هو عبقري الكرة في الشات!\n"
            f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
            f"📢 [قناة F70]({CHAN_LINK}) | 👨‍💻 [المطور]({DEV_LINK})"
        )

        try:
            await query.message.delete()
        except:
            pass

        await app.send_photo(
            chat_id=chat_id,
            photo=footballer_item["image"],
            caption=caption_text,
            reply_markup=InlineKeyboardMarkup([
                [
                    InlineKeyboardButton("⚽ لاعب آخر", callback_data="play_footballer"),
                    InlineKeyboardButton("❌ إغلاق", callback_data="close_game")
                ]
            ])
        )

    # Game: قط وأرنب
    elif data == "play_cat_rabbit":
        intro_text = (
            f"🐰 **لعبة قط وأرنب (أين يختبئ الأرنب؟):**\n\n"
            f"الأرنب الصغير المختبئ تحت أحد الصناديق يهرب من القط المشاكس!\n"
            f"هل تستطيع العثور عليه ومساعدته على أكل الجزر؟ 🥕\n"
            f"اختر صندوقاً من الصناديق الثلاثة لتخمين مكانه 👇:"
        )
        keyboard = InlineKeyboardMarkup([
            [
                InlineKeyboardButton("📦 الصندوق [1]", callback_data="cat_rabbit_guess_1"),
                InlineKeyboardButton("📦 الصندوق [2]", callback_data="cat_rabbit_guess_2"),
                InlineKeyboardButton("📦 الصندوق [3]", callback_data="cat_rabbit_guess_3")
            ],
            [
                InlineKeyboardButton("❌ إغلاق اللعبة", callback_data="close_game")
            ]
        ])
        await query.message.edit_text(text=intro_text, reply_markup=keyboard)

    elif data.startswith("cat_rabbit_guess_"):
        guess = int(data.split("_")[-1])
        winning_cup = random.randint(1, 3)

        boxes = ["📦", "📦", "📦"]
        if guess == winning_cup:
            boxes[guess - 1] = "🐰✨ (ربحت!)"
            result_comment = "🎉 مبارك! كسبت الرهان ووجدت الأرنب اللطيف، وحصل على جزرته المغذية! 🥕🐇"
        else:
            boxes[guess - 1] = "🐱 (قط!)"
            boxes[winning_cup - 1] = "🐰 (أرنب)"
            result_comment = "😢 للأسف! فتحت صندوق القط، والقط يلاحق الأرنب الآن، حاول مرة أخرى!"

        boxes_render = " | ".join(f"**[{i+1}]** {val}" for i, val in enumerate(boxes))

        reveal_text = (
            f"🎭 **نتيجة لعبة قط وأرنب:**\n\n"
            f"اختيارك كان الصندوق: **[{guess}]**\n"
            f"النتيجة النهائية للصناديق:\n"
            f"{boxes_render}\n\n"
            f"{result_comment}\n"
            f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
            f"📢 [قناة F70]({CHAN_LINK}) | 👨‍💻 [المطور]({DEV_LINK})"
        )
        retry_keyboard = InlineKeyboardMarkup([
            [
                InlineKeyboardButton("🔄 العب مجدداً", callback_data="play_cat_rabbit"),
                InlineKeyboardButton("❌ إغلاق", callback_data="close_game")
            ]
        ])
        await query.message.edit_text(text=reveal_text, reply_markup=retry_keyboard, disable_web_page_preview=True)

    # Game: XO SETUP
    elif data == "play_xo":
        xo_intro = (
            f"🎮 **تحدي لعبة ذكاء XO (ثنائية اللاعبين):**\n\n"
            f"المنشئ: {user_mention}\n"
            f"اللاعب الأول `X`: {user_mention}\n"
            f"اللاعب الثاني `O`:بانتظار انضمام لاعب آخر... ⌛\n\n"
            f"اضغط على زر **(الانضمام للعبة 👥)** للتحدي والمواجهة الشرسة!"
        )
        join_kbd = InlineKeyboardMarkup([
            [
                InlineKeyboardButton("👥 الانضمام للتحدي", callback_data="xo_join"),
                InlineKeyboardButton("❌ إلغاء", callback_data="close_game")
            ]
        ])
        
        xo_sessions[chat_id] = {
            "p1": user_id,
            "p1_name": query.from_user.first_name,
            "p2": None,
            "p2_name": None,
            "turn": "X",
            "board": [" ", " ", " ", " ", " ", " ", " ", " ", " "]
        }
        await query.message.edit_text(text=xo_intro, reply_markup=join_kbd)

    elif data == "xo_join":
        if chat_id not in xo_sessions:
            await query.answer("⚠️ اللعبة غير متوفرة حالياً، ابدأ مسبقاً!", show_alert=True)
            return

        session = xo_sessions[chat_id]
        if session["p1"] == user_id:
            await query.answer("⚠️ أنت منشئ اللعبة بالفعل، بانتظار لاعب آخر ينضم!", show_alert=True)
            return

        if session["p2"] is not None:
            await query.answer("⚠️ اللعبة مكتملة بالفعل!", show_alert=True)
            return

        session["p2"] = user_id
        session["p2_name"] = query.from_user.first_name

        await update_xo_board_message(query.message, chat_id)

    elif data.startswith("xo_click_"):
        if chat_id not in xo_sessions:
            await query.answer("⚠️ اللعبة قد انتهت أو تم حدفها!", show_alert=True)
            return

        session = xo_sessions[chat_id]
        grid_id = int(data.split("_")[-1])

        current_player_id = session["p1"] if session["turn"] == "X" else session["p2"]
        if user_id != current_player_id:
            await query.answer("⚠️ ليس دورك للعب الآن! انتظر حركة خصمك.", show_alert=True)
            return

        if session["board"][grid_id] != " ":
            await query.answer("⚠️ هذا المربع مستخدم بالفعل! اختر مربعاً آخر.", show_alert=True)
            return

        session["board"][grid_id] = session["turn"]

        winner = check_xo_winner(session["board"])
        if winner:
            winner_name = session["p1_name"] if winner == "X" else session["p2_name"]
            win_text = (
                f"🎉 **مبروك انتصار اللاعب {winner_name}!**\n\n"
                f"المنافسة الشرسة انتهت بانتصار ساحق لحقيبة الرموز {winner}!\n"
                f"اللوحة النهائية:\n"
                f"{render_text_xo_board(session['board'])}\n"
                f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
                f"💻 مطور البوت: [تليجرام]({DEV_LINK})"
            )
            del xo_sessions[chat_id]
            await query.message.edit_text(text=win_text, reply_markup=get_xo_restart_keyboard(), disable_web_page_preview=True)
            return

        elif " " not in session["board"]:
            tie_text = (
                f"🤝 **تعادل عادل بين الأبطال!**\n\n"
                f"لا يوجد فائز هذه المرة، كانت مواجهة متكافئة بامتياز.\n"
                f"اللوحة النهائية:\n"
                f"{render_text_xo_board(session['board'])}\n"
                f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
                f"💻 مطور البوت: [تليجرام]({DEV_LINK})"
            )
            del xo_sessions[chat_id]
            await query.message.edit_text(text=tie_text, reply_markup=get_xo_restart_keyboard(), disable_web_page_preview=True)
            return

        session["turn"] = "O" if session["turn"] == "X" else "X"
        await update_xo_board_message(query.message, chat_id)


# ----------------------------------------------------------------------------
# 7. XO LOGIC HELPERS
# ----------------------------------------------------------------------------
def check_xo_winner(b: list) -> str:
    win_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]
    for combo in win_combinations:
        if b[combo[0]] == b[combo[1]] == b[combo[2]] != " ":
            return b[combo[0]]
    return ""

def render_text_xo_board(b: list) -> str:
    grid = [v if v != " " else "▫️" for v in b]
    return (
        f" {grid[0]} | {grid[1]} | {grid[2]} \n"
        f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
        f" {grid[3]} | {grid[4]} | {grid[5]} \n"
        f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
        f" {grid[6]} | {grid[7]} | {grid[8]} "
    )

def get_xo_inline_keyboard(board: list) -> InlineKeyboardMarkup:
    buttons = []
    row = []
    for i, val in enumerate(board):
        display_val = val if val != " " else "▫️"
        row.append(InlineKeyboardButton(display_val, callback_data=f"xo_click_{i}"))
        if (i+1) % 3 == 0:
            buttons.append(row)
            row = []
    buttons.append([InlineKeyboardButton("❌ إنهاء المغامرة", callback_data="close_game")])
    return InlineKeyboardMarkup(buttons)

def get_xo_restart_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🔄 جولة صراع جديدة", callback_data="play_xo"),
            InlineKeyboardButton("❌ إغلاق", callback_data="close_game")
        ]
    ])

async def update_xo_board_message(message: Message, chat_id: str):
    session = xo_sessions[chat_id]
    current_turn_player = session["p1_name"] if session["turn"] == "X" else session["p2_name"]
    board_text = (
        f"🔥 **غرفة مواجهة XO التفاعلية:**\n\n"
        f"📦 اللاعب `X`: {session['p1_name']}\n"
        f"📦 اللاعب `O`: {session['p2_name']}\n"
        f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
        f"👑 الدور الحالي للعب: **{current_turn_player} ({session['turn']})**\n"
        f"👇 اضغط على المربع الفارغ أدناه للعب حركتك:"
    )
    await message.edit_text(
        text=board_text,
        reply_markup=get_xo_inline_keyboard(session["board"])
    )


# ----------------------------------------------------------------------------
# 8. FAMOUS PRODUCTS & INTERESTING IMAGES DATA
# ----------------------------------------------------------------------------
FAMOUS_PRODUCTS = {
    "ايفون": {
        "name": "آيفون (iPhone)",
        "industry": "الهواتف الذكية والأجهزة التقنية",
        "maker": "شركة أبل (Apple Inc.) - الولايات المتحدة الأمريكية",
        "details": "سلسلة من الهواتف الذكية المصممة والمصنعة بواسطة شركة أبل. يعمل بنظام iOS وتم إطلاق النسخة الأولى منه عام 2007 بواسطة ستيف جوبز، ليحدث ثورة تقنية وتاريخية في عالم الهواتف الذكية المحمولة."
    },
    "آيفون": {
        "name": "آيفون (iPhone)",
        "industry": "الهواتف الذكية والأجهزة التقنية",
        "maker": "شركة أبل (Apple Inc.) - الولايات المتحدة الأمريكية",
        "details": "سلسلة من الهواتف الذكية المصممة والمصنعة بواسطة شركة أبل. يعمل بنظام iOS وتم إطلاق النسخة الأولى منه عام 2007 بواسطة ستيف جوبز، ليحدث ثورة تقنية وتاريخية في عالم الهواتف الذكية المحمولة."
    },
    "بيبسي": {
        "name": "بيبسي (Pepsi)",
        "industry": "المشروبات الغازية والأغذية",
        "maker": "شركة بيبسيكو (PepsiCo) - الولايات المتحدة الأمريكية",
        "details": "مشروب غازي شهير تم إنتاجه وتصنيعه لأول مرة في عام 1893 بواسطة الصيدلي كالب برادهام، ثم تطور ليصبح واحداً من أكبر العلامات التجارية للمشروبات الغازية والأغذية عالمياً."
    },
    "كوكاكولا": {
        "name": "كوكاكولا (Coca-Cola)",
        "industry": "المشروبات الغازية",
        "maker": "شركة كوكاكولا (The Coca-Cola Company) - الولايات المتحدة الأمريكية",
        "details": "مشروب مياه غازية مكربنة تم اختراعه عام 1886 بواسطة الصيدلي جون بيمبرتون في أتلانتا. يعتبر من أشهر رموز الثقافة الاستهلاكية الأمريكية والشركات التجارية الأكبر على الإطلاق."
    },
    "اندومي": {
        "name": "إندومي (Indomie)",
        "industry": "المعكرونة الفورية (نودلز)",
        "maker": "شركة إندوفود (Indofood) - إندونيسيا",
        "details": "أشهر علامة تجارية للشعيرية سريعة التحضير في العالم. تم إطلاقها لأول مرة عام 1972 وحققت انتشاراً عائلياً واسعاً بفضل سرعة إعدادها ونكهاتها الفريدة والمحبوبة."
    },
    "إندومي": {
        "name": "إندومي (Indomie)",
        "industry": "المعكرونة الفورية (نودلز)",
        "maker": "شركة إندوفود (Indofood) - إندونيسيا",
        "details": "أشهر علامة تجارية للشعيرية سريعة التحضير في العالم. تم إطلاقها لأول مرة عام 1972 وحققت انتشاراً عائلياً واسعاً بفضل سرعة إعدادها ونكهاتها الفريدة والمحبوبة."
    },
    "تويوتا": {
        "name": "تويوتا (Toyota)",
        "industry": "صناعة السيارات والمركبات",
        "maker": "شركة تويوتا للسيارات (Toyota Motor Corporation) - اليابان",
        "details": "أكبر شركة سيارات في العالم من حيث الإنتاج والمبيعات. تأسست عام 1937 بواسطة كيتشيرو تويودا، وتشتهر باعتماديتها وأمانها وابتكارها المستمر لسيارات الهايبرد الموفرة للطاقة."
    },
    "سامسونج": {
        "name": "سامسونج (Samsung)",
        "industry": "الإلكترونيات والتقنيات المتكاملة",
        "maker": "مجموعة سامسونج (Samsung Group) - كوريا الجنوبية",
        "details": "تكتل صناعي كوري جنوبي ضخم تأسس عام 1938. تقود سامسونج مبيعات الهواتف المحمولة الذكية (سلسلة (Galaxy والشاشات المتقدمة وأشباه الموصلات والرقائق الدقيقة عالمياً."
    },
    "أديداس": {
        "name": "أديداس (Adidas)",
        "industry": "الملابس والأحذية والمستلزمات الرياضية",
        "maker": "أديداس جروب (Adidas AG) - ألمانيا",
        "details": "الشركة الأوروبية الأكبر في صناعة المستلزمات والألبسة والأحذية الرياضية لجميع الألعاب. تأسست عام 1949 بواسطة أدولف داسلر وتتميز بشعار الخطوط الثلاثة الكلاسيكية."
    },
    "اديداس": {
        "name": "أديداس (Adidas)",
        "industry": "الملابس والأحذية والمستلزمات الرياضية",
        "maker": "أديداس جروب (Adidas AG) - ألمانيا",
        "details": "الشركة الأوروبية الأكبر في صناعة المستلزمات والألبسة والأحذية الرياضية لجميع الألعاب. تأسست عام 1949 بواسطة أدولف داسلر وتتميز بشعار الخطوط الثلاثة الكلاسيكية."
    },
    "بلايستيشن": {
        "name": "بلايستيشن (PlayStation)",
        "industry": "أجهزة الترفيه والألعاب الإلكترونية الترفيهية",
        "maker": "شركة سوني للترفيه التفاعلي (Sony) - اليابان",
        "details": "سلسلة أجهزة ألعاب رائدة تم إطلاق أول إصدار منها في عام 1994 بواسطة شركة سوني. قادت بلايستيشن ثورة الألعاب الرسومية ثلاثية الأبعاد ونمت لتصبح منصة الترفيه الأولى عالمياً لللاعبين."
    }
}

INTERESTING_IMAGES = [
    {
        "url": "https://images.unsplash.com/photo-1451187580459-43490279c0fa?q=80&w=1000",
        "description": "🌌 **مجرة درب التبانة والمجرات البعيدة:**\n\nالكون مليء بالمليارات من المجرات، وتحتوي مجرتنا وحدها على أكثر من 100 مليار نجم وكوكب. الفضاء الخارجي هو عالم غامض وواسع لا حدود له!"
    },
    {
        "url": "https://images.unsplash.com/photo-1546182990-dffeafbe841d?q=80&w=1000",
        "description": "🦁 **الأسد الأفريقي (ملك الغابة):**\n\nأحد أقوى السنوريات المفترسة، يعيش في مجموعات تسمى زمر. يرمز الأسد للقوة والشجاعة والمهابة عبر العصور السالفة."
    },
    {
        "url": "https://images.unsplash.com/photo-1564507592333-c60657eea523?q=80&w=1000",
        "description": "🕌 **تاج محل في الهند:**\n\nأحد عجائب الدنيا السبع الحديثة. ضريح من مرمر أبيض بناه الإمبراطور شاه جهان تخليداً لذكرى زوجته ممتاز محل، ويعد هرم الصرح للفن المعماري المعقد."
    },
    {
        "url": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?q=80&w=1000",
        "description": "🏖️ **شواطئ المالديف الاستوائية:**\n\nجزر ساحرة بنقاء مياهها الفيروزية ورمالها البيضاء الناعمة. تعد المالديف من أجمل الوجهات السياحية في العالم للاستجمام والهدوء الطبيعي."
    },
    {
        "url": "https://images.unsplash.com/photo-1470071459604-3b5ec3a7fe05?q=80&w=1000",
        "description": "⛰️ **الطبيعة السويسرية الخلابة:**\n\nججبال الألب الشاهقة المغطاة بالثلوج والوديان الخضراء المورقة والمياه العذبة الجارية. تجسيد للجمال الطبيعي على الأرض!"
    }
]

# Basic normalized Arabic processing
def normalize_arabic(text: str) -> str:
    replacements = {
        "أ": "ا", "إ": "ا", "آ": "ا",
        "ة": "ه", "ى": "ي"
    }
    res = text.strip()
    for key, val in replacements.items():
        res = res.replace(key, val)
    return res.lower()

# ----------------------------------------------------------------------------
# 9. GENERAL INTERACTIVE MESSAGE LISTENER
# ----------------------------------------------------------------------------
@app.on_message(filters.text & ~filters.command(["start", "help"]))
async def general_message_listener(client: Client, message: Message):
    chat_id = message.chat.id
    user_text = message.text.strip()
    normalized_text = normalize_arabic(user_text)

    # 1. First priority: Check if there is an active guessing game session
    if chat_id in game_sessions:
        session = game_sessions[chat_id]
        correct_answer = session["answer"]
        game_type = session["game"]

        raw_user = normalize_arabic(user_text)
        raw_correct = normalize_arabic(correct_answer)

        if raw_user == raw_correct or raw_correct in raw_user:
            user_mention = message.from_user.mention
            prizes = ["أقوى تصفيق حار 👏", "كأس العباقرة المؤقت 🏆", "مكافأة معنوية فخمة ⭐"]
            prize = random.choice(prizes)

            congratulations_text = (
                f"🎉 **كفو يا بطل! إجابة صحيحة من العبقري:** {user_mention}\n\n"
                f"ℹ️ **الجواب الصحيح:** « {correct_answer} »\n"
                f"💥 **الجائزة المقدرة:** {prize}\n\n"
                f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
                f"اضغط على الأزرار بالأسفل لاستدعاء تحدٍ جديد 👇"
            )

            retry_cb = f"play_{game_type}"
            if game_type == "unscramble":
                button_lbl = "🧩 تفكيك جديد"
            elif game_type == "flags":
                button_lbl = "🏳️ علم دولة آخر"
            else:
                button_lbl = "⚽ لاعب كورة آخر"

            del game_sessions[chat_id]

            await message.reply_text(
                text=congratulations_text,
                reply_markup=InlineKeyboardMarkup([
                    [
                        InlineKeyboardButton(button_lbl, callback_data=retry_cb),
                        InlineKeyboardButton("❌ إغلاق", callback_data="close_game")
                    ]
                ]),
                disable_web_page_preview=True
            )
            return

    # 2. Second priority: Respond to specific interactive triggers and direct game activation
    
    # Trigger Flags: "أعلام", "اعلام", "علم", "العلم", "flags"
    if normalized_text in ["اعلام", "أعلام", "علم", "العلم", "العلام", "الأعلام", "flags", "flag", "لعبة الاعلام", "لعبة الأعلام"]:
        if chat_id in game_sessions:
            del game_sessions[chat_id]
        flag_item = random.choice(FLAGS_LIST)
        game_sessions[chat_id] = {
            "game": "flags",
            "answer": flag_item["answer"]
        }
        caption_text = (
            f"🏳️ **تحدي تخمين الأعلام الاستباقي:**\n\n"
            f"خمن اسم الدولة صاحبة هذا العلم؟\n"
            f"💡 **اكتب الحل الصحيح في الشات مباشرة!**\n\n"
            f"🏆 أسرع لاعب سيحصل على تحية ورصيد انتصار!\n"
            f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
            f"📢 [قناة F70]({CHAN_LINK}) | 👨‍💻 [المطور]({DEV_LINK})"
        )
        await message.reply_photo(
            photo=flag_item["image"],
            caption=caption_text,
            reply_markup=InlineKeyboardMarkup([
                [
                    InlineKeyboardButton("🏳️ علم آخر", callback_data="play_flags"),
                    InlineKeyboardButton("❌ إغلاق", callback_data="close_game")
                ]
            ])
        )
        return

    # Trigger Owner: "owner"
    elif normalized_text in ["owner", "المالك", "مالك البوت"]:
        await message.reply_text("Sorry, the owner is currently unavailable.")
        return

    # Trigger Developer: "developer", "the developer", "المطور", "مطور"
    elif normalized_text in ["developer", "the developer", "مطور", "المطور", "مطور البوت"]:
        dev_username = DEV_LINK.split("t.me/")[-1].replace("@", "").strip()
        try:
            dev_user = await client.get_users(dev_username)
            username_to_show = f"@{dev_user.username}" if dev_user.username else f"@{dev_username}"
            photo_id = None
            async for photo in client.get_chat_photos(dev_user.id, limit=1):
                photo_id = photo.file_id
                break
        except Exception:
            username_to_show = f"@{dev_username}"
            photo_id = None

        caption_text = (
            f"🧔 **معلومات المطور (Developer Info):**\n\n"
            f"👤 **اسم المطور:** {username_to_show}\n"
            f"🔗 **المعرف:** {username_to_show}\n\n"
            f"للتواصل والاستفسار، اضغط على الزر بالأسفل 👇"
        )
        
        reply_markup = InlineKeyboardMarkup([
            [
                InlineKeyboardButton("📬 تواصل مع المطور", url=DEV_LINK)
            ]
        ])

        if photo_id:
            try:
                await message.reply_photo(
                    photo=photo_id,
                    caption=caption_text,
                    reply_markup=reply_markup
                )
                return
            except Exception:
                pass
                
        await message.reply_text(
            text=caption_text,
            reply_markup=reply_markup,
            disable_web_page_preview=True
        )
        return

    # Trigger Footballer / Photos: "صور", "صورة", "صوره", "الصور", "كورة", "كوره", "لاعب", "photos"
    elif normalized_text in ["صور", "صورة", "صوره", "الصور", "الاحوال", "الصور الترفيهية", "photos", "photo", "كورة", "كورة قدم", "كرة قدم", "كوره", "كرة", "لاعب", "لاعبين", "اللاعبين", "لاعب كورة", "تخمين لاعب", "خمن اللاعب", "football", "soccer", "football game", "soccer game"]:
        if chat_id in game_sessions:
            del game_sessions[chat_id]
        footballer_item = random.choice(FOOTBALLERS_LIST)
        game_sessions[chat_id] = {
            "game": "footballer",
            "answer": footballer_item["answer"]
        }
        caption_text = (
            f"⚽ **تحدي نجوم كرة القدم:**\n\n"
            f"من هو اللاعب الذي تشاهده في هذه الصورة؟\n"
            f"💡 **اكتب الحل في الشات مباشرة!**\n\n"
            f"🏆 دعنا نرى من هو عبقري الكرة في الشات!\n"
            f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
            f"📢 [قناة F70]({CHAN_LINK}) | 👨‍💻 [المطور]({DEV_LINK})"
        )
        await message.reply_photo(
            photo=footballer_item["image"],
            caption=caption_text,
            reply_markup=InlineKeyboardMarkup([
                [
                    InlineKeyboardButton("⚽ لاعب آخر", callback_data="play_footballer"),
                    InlineKeyboardButton("❌ إغلاق", callback_data="close_game")
                ]
            ])
        )
        return

    # Trigger Unscramble: "فكك", "تفكيك", "فكك الكلمة"
    elif normalized_text in ["فكك", "تفكيك", "فكك الكلمة", "فكك الكلمه", "تفكيك الكلمة", "تفكيك الكلمه", "unscramble", "unscramble word", "ترتيب الكلمة", "ترتيب الكلمه"]:
        if chat_id in game_sessions:
            del game_sessions[chat_id]
        word_item = random.choice(UNSCRAMBLE_WORDS)
        game_sessions[chat_id] = {
            "game": "unscramble",
            "answer": word_item["original"]
        }
        prompt_text = (
            f"🧩 **لعبة فكك الكلمة الممتعة:**\n\n"
            f"قم بتجميع الحروف التالية لتكوين الكلمة الصحيحة:\n"
            f"👉 「 `{word_item['scrambled']}` 」\n\n"
            f"💡 **اكتب الحل في الشات مباشرة!**\n"
            f"أسرع شخص يكتب الكلمة بشكل صحيح هو الفائز. 🏆\n"
            f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
            f"📢 [قناة F70]({CHAN_LINK}) | 👨‍💻 [المطور]({DEV_LINK})"
        )
        await message.reply_text(
            text=prompt_text,
            reply_markup=InlineKeyboardMarkup([
                [
                    InlineKeyboardButton("💡 الكلمة التالية", callback_data="play_unscramble"),
                    InlineKeyboardButton("❌ إغلاق", callback_data="close_game")
                ]
            ]),
            disable_web_page_preview=True
        )
        return

    # Trigger Sarahah: "صراحة", "صراحه", "الصراحة", "الصراحه", "sarahah"
    elif normalized_text in ["صراحة", "صراحه", "الصراحة", "الصراحه", "sarahah", "frankly"]:
        question = random.choice(SARAHAN_QUESTIONS)
        user_mention = message.from_user.mention
        msg_text = (
            f"🎯 **لعبة صراحة الساخنة:**\n\n"
            f"« {question} »\n\n"
            f"المستلم: {user_mention}\n"
            f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
            f"📢 [قناة F70]({CHAN_LINK}) | 👨‍💻 [المطور]({DEV_LINK})"
        )
        await message.reply_text(
            text=msg_text,
            reply_markup=get_game_control_keyboard("sarahah"),
            disable_web_page_preview=True
        )
        return

    # Trigger Cut / Twist: "قصة", "قصه", "قص شريط", "قص", "كت", "تحدي كت", "cut"
    elif normalized_text in ["قصة", "قصه", "قص شريط", "قص", "كت", "كلت", "تحدي كت", "cut"]:
        prompt = random.choice(CUT_PROMPTS)
        user_mention = message.from_user.mention
        msg_text = (
            f"✂️ **تحدي كت تويت المشوق:**\n\n"
            f"« {prompt} »\n\n"
            f"المستهدف: {user_mention}\n"
            f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
            f"📢 [قناة F70]({CHAN_LINK}) | 👨‍💻 [المطور]({DEV_LINK})"
        )
        await message.reply_text(
            text=msg_text,
            reply_markup=get_game_control_keyboard("cut"),
            disable_web_page_preview=True
        )
        return

    # Trigger Ask me: "اسألني", "اسالني", "أسألني", "ask", "ask me"
    elif normalized_text in ["اسألني", "اسالني", "أسألني", "اسالني سؤال", "ask", "ask me", "اسئله", "أسئلة"]:
        question = random.choice(ASK_QUESTIONS)
        user_mention = message.from_user.mention
        msg_text = (
            f"❓ **لعبة اسألني الفكرية:**\n\n"
            f"« {question} »\n\n"
            f"السائل: بوت F70 🤖\n"
            f"المجيب: {user_mention}\n"
            f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
            f"📢 [قناة F70]({CHAN_LINK}) | 👨‍💻 [المطور]({DEV_LINK})"
        )
        await message.reply_text(
            text=msg_text,
            reply_markup=get_game_control_keyboard("ask"),
            disable_web_page_preview=True
        )
        return

    # Trigger Cat & Rabbit game: "قط وارنب" or "قط وأرنب"
    elif normalized_text in ["قط وارنب", "قط وأرنب", "لعبة قط وارنب", "لعبة قط وأرنب", "صناديق", "صندوق", "box", "boxes", "cat rabbit"]:
        intro_text = (
            f"🐰 **لعبة قط وأرنب (أين يختبئ الأرنب؟):**\n\n"
            f"الأرنب الصغير المختبئ تحت أحد الصناديق يهرب من القط المشاكس!\n"
            f"هل تستطيع العثور عليه ومساعدته على أكل الجزر? 🥕\n"
            f"اختر صندوقاً من الصناديق الثلاثة لتخمين مكانه 👇:"
        )
        keyboard = InlineKeyboardMarkup([
            [
                InlineKeyboardButton("📦 الصندوق [1]", callback_data="cat_rabbit_guess_1"),
                InlineKeyboardButton("📦 الصندوق [2]", callback_data="cat_rabbit_guess_2"),
                InlineKeyboardButton("📦 الصندوق [3]", callback_data="cat_rabbit_guess_3")
            ],
            [
                InlineKeyboardButton("❌ إغلاق اللعبة", callback_data="close_game")
            ]
        ])
        await message.reply_text(text=intro_text, reply_markup=keyboard)
        return

    # Trigger Cat: "قط" or "قطه" or "قطة"
    elif normalized_text in ["قط", "قطه", "قطة", "القط", "cat"]:
        cat_desc = (
            "🐱 **القط الأليف الجميل (Cat):**\n\n"
            "القط أو الهر هو حيوان ثديي أليف ينتمي إلى فصيلة السنوريات. "
            "تم استئناسه من قبل البشر في المنازل منذ آلاف السنين لطبيعته اللطيفة ونظافته العالية.\n\n"
            "تتميز القطط بالمرونة والفضول العالي وحب اللعب والغزل مع أصحابها، وهي مخلوقات تزيد المكان حيوية وبهجة! 🐾 can_be_changed"
        )
        await message.reply_photo(
            photo="https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?q=80&w=1000",
            caption=cat_desc
        )
        return

    # Trigger Rabbit: "أرنب" or "ارنب" or "الأرنب"
    elif normalized_text in ["أرنب", "ارنب", "الارنب", "الأرنب", "rabbit"]:
        rabbit_desc = (
            "🐰 **الأرنب اللطيف والسريع (Rabbit):**\n\n"
            "الأرنب هو حيوان ثديي مستأنس وعشبي مشهور بوجود أكثر من فصيلة له حول العالم. "
            "تتميز الأرانب بآذانها الطويلة الحسّاسة وفروها الوثير السميك الناعم وساقيها الخلفيتين القويتين اللتين تمكنانها من القفز السريع هرباً من الحيوانات المفترسة.\n\n"
            "حيوان هادئ واجتماعي جداً يحب أكل الجزر 🥕 والأعشاب الخضراء الطازجة!"
        )
        await message.reply_photo(
            photo="https://images.unsplash.com/photo-1585110396000-c9ffd4e4b308?q=80&w=1000",
            caption=rabbit_desc
        )
        return

    # Trigger XO: "اكس او" or "اكس أو" or "xo"
    elif normalized_text in ["اكس او", "اكس اوه", "اكس أو", "xo", "play xo"]:
        user_mention = message.from_user.mention
        xo_intro = (
            f"🎮 **تحدي لعبة ذكاء XO (ثنائية اللاعبين):**\n\n"
            f"المنشئ: {user_mention}\n"
            f"اللاعب الأول `X`: {user_mention}\n"
            f"اللاعب الثاني `O`:بانتظار انضمام لاعب آخر... ⌛\n\n"
            f"اضغط على زر **(الانضمام للعبة 👥)** للتحدي والمواجهة الشرسة!"
        )
        join_kbd = InlineKeyboardMarkup([
            [
                InlineKeyboardButton("👥 الانضمام للتحدي", callback_data="xo_join"),
                InlineKeyboardButton("❌ إلغاء", callback_data="close_game")
            ]
        ])
        xo_sessions[chat_id] = {
            "p1": message.from_user.id,
            "p1_name": message.from_user.first_name,
            "p2": None,
            "p2_name": None,
            "turn": "X",
            "board": [" ", " ", " ", " ", " ", " ", " ", " ", " "]
        }
        await message.reply_text(text=xo_intro, reply_markup=join_kbd)
        return

    # Trigger Bot Greeting: "F70" or "70"
    elif "f70" in normalized_text or "70" in normalized_text or normalized_text in ["f70", "70", "بوت 70", "بوت f70"]:
        is_group = "group" in str(message.chat.type).lower()
        tips = [
            "🧠 **لعبة اسألني** تحتوي على قائمة ضخمة من الأسئلة الثقافية الفكرية، جربها لحشد التفاعل!",
            "⚽ **لعبة خمن اللاعب** تعرض صوراً مشفرة لألمع نجوم الكرة، هل يعيش بينكم عباقرة كرويون؟",
            "🧩 **لعبة فكك الكلمة** ممتازة لاختبار سرعة الكتابة بين الأعضاء بالمجموعة!",
            "🐺 **لعبة قط وأرنب** تختبر درجة حدسكم المباشر للعثور على الأرنب بنجاح!"
        ]
        chosen_tip = random.choice(tips)
        
        if is_group:
            group_title = message.chat.title if message.chat.title else "المجموعة"
            welcome_greeting = (
                f"أهلاً بك يا {message.from_user.mention}! أنا البوت التفاعلي والترفيهي **F70** 🤖✨\n\n"
                f"سعيد جداً بالتواجد والتفاعل معكم في جروبنا الجميل **{group_title}**! 👥💞\n\n"
                f"ℹ️ **تلميحة البوت سريعة:** 👇\n{chosen_tip}\n\n"
                f"💡 هل ترغب في سكب بعض المرح بين الأعضاء الآن؟\n"
                f"أرسل الكلمة السحرية **كازان** في الشات لإثارة جو الألعاب التفاعلية الجماعية فوراً! 👇🔥"
            )
        else:
            welcome_greeting = (
                f"أهلاً بك يا {message.from_user.mention}! أنا البوت التفاعلي والذكي **F70** 🤖✨\n\n"
                f"يسعدني جداً الرد عليك والتفاعل معك في الشات والجروبات والمحادثات الخاصة!\n\n"
                f"ℹ️ **تلميحة سريعة:** 👇\n{chosen_tip}\n\n"
                f"💡 هل ترغب في تشغيل الألعاب وتجربة الأزرار التفاعلية معنا الآن؟\n"
                f"قم بكتابة الكلمة السحرية **كازان** في الشات لإظهار قائمة الألعاب المتاحة فوراً! 👇🔥"
            )
        await message.reply_text(welcome_greeting)
        return

    # Trigger Menu Option: "كازان"
    elif "كازان" in normalized_text or normalized_text in ["كازان", "كازن", "cazan"]:
        is_group = "group" in str(message.chat.type).lower()
        if is_group:
            group_title = message.chat.title if message.chat.title else "المجموعة"
            welcome_text = (
                f"مرحباً بأعضاء جروب **{group_title}** الأوفياء! 🥳✨\n"
                f"تم استدعاء منصة ألعاب **F70** الترفيهية والتفاعلية بنجاح مذهل 🪐🎮.\n\n"
                f"👤 المستدعي: {message.from_user.mention}\n"
                f"• مطور البوت الغالي: [X_f70]({DEV_LINK})\n"
                f"• قناة البوت الرسمية: [VOID_F70]({CHAN_LINK})\n\n"
                f"اختر أي تحدي من الأزرار الملونة بالأسفل وسيتفاعل البوت معكم جماعياً في الشات 👇:"
            )
            await send_welcome_with_photo(
                client=client,
                chat_id=message.chat.id,
                text=welcome_text,
                reply_markup=get_main_keyboard()
            )
        else:
            welcome_text = (
                f"مرحباً بك يا {message.from_user.mention}! 🥳✨ أهلاً بك في منصة **F70** الترفيهية التفاعلية.\n\n"
                f"• المطور الغالي: [X_f70]({DEV_LINK})\n"
                f"• قناة البوت الرسمية: [VOID_F70]({CHAN_LINK})\n\n"
                f"اختر أي تحدي من الأزرار الملونة بالأسفل للعب والمرح فوراً 👇:"
            )
            await send_welcome_with_photo(
                client=client,
                chat_id=message.chat.id,
                text=welcome_text,
                reply_markup=get_main_keyboard(),
                target_user_id=message.from_user.id
            )
        return

    # Trigger Picture Definition: "صورة"
    elif "صورة" in normalized_text or "صوره" in normalized_text:
        img_item = random.choice(INTERESTING_IMAGES)
        await message.reply_photo(
            photo=img_item["url"],
            caption=img_item["description"]
        )
        return

    # Trigger Product Lookup:starts with "منتج" or contains "منتج"
    elif "منتج" in normalized_text:
        # Extract product query after word "منتج"
        product_query = ""
        parts = user_text.split("منتج", 1)
        if len(parts) > 1:
            product_query = parts[1].strip()
        else:
            product_query = user_text.replace("منتج", "").strip()

        # Clean search
        def clean_search(t):
            repl = {"أ": "ا", "إ": "ا", "آ": "ا", "ة": "ه", "ى": "ي"}
            res = t.lower().strip()
            for k, v in repl.items():
                res = res.replace(k, v)
            return res

        cleaned_q = clean_search(product_query)

        matched = None
        if cleaned_q:
            for k, val in FAMOUS_PRODUCTS.items():
                if k in cleaned_q or cleaned_q in k:
                    matched = val
                    break

        if matched:
            response_text = (
                f"🔍 **تفاصيل المنتج الموثق بدقة:**\n\n"
                f"📦 **الاسم التجاري:** {matched['name']}\n"
                f"⚙️ **مجال الصناعة:** {matched['industry']}\n"
                f"🏭 **الجهة الصانعة والمصنع:** {matched['maker']}\n\n"
                f"ℹ️ **نبذة وتفاصيل:** {matched['details']}\n"
                f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
                f"📢 [قناة F70]({CHAN_LINK}) | 👨‍💻 [المطور]({DEV_LINK})"
            )
        else:
            prod_name = product_query if product_query else user_text
            response_text = (
                f"🔍 **تفاصيل المنتج المبحوث عنه:**\n\n"
                f"📦 **الاسم المذكور:** {prod_name}\n"
                f"⚙️ **التصنيف المتوقع:** منتج صناعي / تجاري استهلاكي في السوق\n"
                f"🌍 **بلد المنشأ المتوقع:** غير محدد بدقة / متعدد الجنسيات\n"
                f"🏭 **الشركة المصنعة:** تعود ملكيتها وعلامتها التجارية لشركات رائدة في هذا المجال\n\n"
                f"💡 *توضيح البوت:* للحصول على تفاصيل كاملة ومثبتة، جرب كتابة أسماء منتجات شهيرة مثل: (آيفون، بيبسي، إندومي، تويوتا، سامسونج، أديداس، بلايستيشن، كوكاكولا)!"
            )
        await message.reply_text(response_text)
        return


# ----------------------------------------------------------------------------
# 10. RUN THE CLIENT MAIN ENTRY POINT
# ----------------------------------------------------------------------------
if __name__ == "__main__":
    print("-" * 50)
    print("F70 Bot is launching beautifully on Telegram...")
    print(f"Developer Support Link: {DEV_LINK}")
    print(f"Official Channel Link: {CHAN_LINK}")
    print("Be sure you have entered the correct BOT_TOKEN format!")
    print("-" * 50)
    
    app.run()
