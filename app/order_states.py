from aiogram.fsm.state import State, StatesGroup


class OrderStates(StatesGroup):
    waiting_for_title = State()


class CompanyStates(StatesGroup):
    waiting_for_name = State()