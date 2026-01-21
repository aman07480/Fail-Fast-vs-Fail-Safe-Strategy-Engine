# strategies/resolver.py
from strategies.config import API_STRATEGIES
from strategies.types import FAIL_FAST, FAIL_SAFE

def get_strategy(view_name):
    return API_STRATEGIES.get(view_name, FAIL_FAST)
