from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.filters.command import CommandObject
from aiogram.types import Message

from keyboards import start_keyboard
from services.referral import handle_start_param

router = Router(name="start")


def build_welcome_text(first_name: str | None) -> str:
    name = first_name or "do'st"
    return (
        f"👋 Assalomu alaykum, {name}!\n\n"
        "Ba’zan inson o‘zining kuchli tomonlarini biladi, lekin ulardan qayerda va "
        "qanday foydalanishni tushunmaydi.\n\n"
        "“O‘zingizni anglash” testi sizga:\n\n"
        "✅ kuchli jihatlaringizni aniqlashga\n"
        "✅ qarorlarni nega aynan shunday qabul qilishingizni tushunishga\n"
        "✅ sizga mos faoliyat va kasb yo‘nalishlarini ko‘rishga\n"
        "✅ rivojlanishingiz kerak bo‘lgan tomonlarni bilishga yordam beradi\n\n"
        "🧠 Test 24 ta sodda savoldan iborat.\n"
        "⏱ Taxminan 4–5 daqiqa vaqt oladi.\n\n"
        "Quyidagi tugmani bosing va o‘zingizni yaxshiroq anglashni boshlang 👇"
    )


@router.message(CommandStart())
async def cmd_start(message: Message, command: CommandObject) -> None:
    user = message.from_user
    if not user:
        return

    start_param = (command.args or "").strip() or None
    await handle_start_param(user.id, start_param)

    await message.answer(
        build_welcome_text(user.first_name),
        reply_markup=start_keyboard(),
    )
