import textwrap
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from settings import Settings as sett

from .. import callback_datas as calls


def auth_text():
    config = sett.get("config")
    
    api_key = f"✅ Задан ({len(config['playerok']['api'].get('api_key', ''))} симв.)" if config["playerok"]["api"].get("api_key") else "❌ Не задан"
    user_agent = config["playerok"]["api"]["user_agent"] or "❌ Не задано"
    
    txt = textwrap.dedent(f"""
        <b>🔒 Авторизация</b>

        <b>🔑 API-ключ:</b> {api_key}
        <b>🎩 User Agent:</b> {user_agent}
    """)
    return txt


def auth_kb():
    config = sett.get("config")
    
    api_key = f"✅ Задан ({len(config['playerok']['api'].get('api_key', ''))} симв.)" if config["playerok"]["api"].get("api_key") else "❌ Не задан"
    user_agent = config["playerok"]["api"]["user_agent"] or "❌ Не задано"
    
    rows = [
        [InlineKeyboardButton(text=f"🔑 API-ключ: {api_key}", callback_data="enter_api_key")],
        [InlineKeyboardButton(text=f"🎩 User Agent: {user_agent}", callback_data="enter_user_agent")],
        [InlineKeyboardButton(text="⬅️ Назад", callback_data=calls.MenuNavigation(to="default").pack())]
    ]
    kb = InlineKeyboardMarkup(inline_keyboard=rows)
    return kb


def auth_float_text(placeholder: str):
    txt = textwrap.dedent(f"""
        <b>🔒 Авторизация</b>
        \n{placeholder}
    """)
    return txt


def session_ended_text():
    return (
        "🔑 <b>API-ключ Playerok не принят</b>"
        "\n\nПроверьте срок действия ключа и выпустите новый, если ключ отозван или опубликован."
        " После сохранения ключа бот перезапустится."
        "\n\nПосле этого бот перезапустится сам"
    )


def session_ended_kb():
    rows = [[InlineKeyboardButton(text="🔑 Прислать API-ключ", callback_data="session_api_key")]]
    return InlineKeyboardMarkup(inline_keyboard=rows)


def session_cookies_kb():
    rows = [[InlineKeyboardButton(text="⬅️ Назад", callback_data="session_cookies_cancel")]]
    return InlineKeyboardMarkup(inline_keyboard=rows)
