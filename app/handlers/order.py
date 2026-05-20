from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from app.services.api_client import (
    create_order,
    create_company,
    get_orders,
    apply_order,
)
from app.states.order_states import OrderStates, CompanyStates

router = Router()


@router.message(Command("create_order"))
async def create_order_command(message: Message, state: FSMContext):
    await state.clear()
    await state.set_state(OrderStates.waiting_for_title)
    await message.answer("Введите название заказа:")


@router.message(OrderStates.waiting_for_title)
async def process_order_title(message: Message, state: FSMContext):
    title = (message.text or "").strip()

    if not title:
        await message.answer("Название не может быть пустым")
        return

    try:
        result = await create_order(title)

        await message.answer(
            f"Заказ создан ✅\n\n"
            f"ID: {result.get('id')}\n"
            f"Название: {result.get('title')}"
        )
    except Exception as e:
        await message.answer(f"Ошибка при создании заказа: {e}")
    finally:
        await state.clear()


@router.message(Command("create_company"))
async def create_company_command(message: Message, state: FSMContext):
    await state.clear()
    await state.set_state(CompanyStates.waiting_for_name)
    await message.answer("Введите название компании:")


@router.message(CompanyStates.waiting_for_name)
async def process_company_name(message: Message, state: FSMContext):
    name = (message.text or "").strip()

    if not name:
        await message.answer("Название компании не может быть пустым")
        return

    try:
        result = await create_company(name)

        await message.answer(
            f"Компания создана ✅\n\n"
            f"ID: {result.get('id')}\n"
            f"Название: {result.get('name')}"
        )
    except Exception as e:
        await message.answer(f"Ошибка при создании компании: {e}")
    finally:
        await state.clear()


@router.message(Command("orders"))
async def orders_command(message: Message, state: FSMContext):
    await state.clear()

    try:
        orders = await get_orders()

        if not orders:
            await message.answer("Заказов пока нет.")
            return

        text = "📦 Список заказов:\n\n"

        for order in orders:
            text += (
                f"ID: {order.get('id')}\n"
                f"Название: {order.get('title')}\n"
                f"Компания: {order.get('company', '-')}\n"
                f"Бюджет: {order.get('budget', '-')}\n"
                f"----------------------\n"
            )

        await message.answer(text)
    except Exception as e:
        await message.answer(f"Ошибка при получении заказов: {e}")


@router.message(Command("apply"))
async def apply_command(message: Message, state: FSMContext):
    await state.clear()

    try:
        parts = (message.text or "").split()

        if len(parts) != 2:
            await message.answer("Используй: /apply ID\nПример: /apply 1")
            return

        order_id = parts[1]
        result = await apply_order(order_id)

        await message.answer(result.get("message", "Отклик отправлен ✅"))
    except Exception as e:
        await message.answer(f"Ошибка при отклике: {e}")