# Pair mode

_pair_last_my_answer = 1
_pair_repeat = 1
_pair_punish = 0


def Kurin_V_S_pair(opp_answer: int, points: int):
    global _pair_last_my_answer, _pair_repeat, _pair_punish

    if opp_answer == -1:
        _pair_last_my_answer = 1
        _pair_repeat = 1
        _pair_punish = 0
        return 1

    if opp_answer == 0 and points == 0:
        _pair_punish = 2

    if _pair_punish > 0:
        my_answer = 0
        _pair_punish -= 1
    else:
        my_answer = 1 if opp_answer == 1 else 0

    if my_answer == _pair_last_my_answer:
        _pair_repeat += 1
    else:
        _pair_repeat = 1

    if _pair_repeat >= 5:
        my_answer = 1 - my_answer
        _pair_repeat = 1

    _pair_last_my_answer = my_answer
    return my_answer



# Net mode

_net_last_my_answer = 1
_net_repeat = 1
_net_punish = 0
_net_rounds = 0
_net_total = 0


def Kurin_V_S_net(opp_answer: int, points: int):
    global _net_last_my_answer, _net_repeat, _net_punish, _net_rounds, _net_total

    if opp_answer == -1:  # new opponent
        _net_last_my_answer = 1
        _net_repeat = 1
        _net_punish = 0
        _net_rounds = 0
        _net_total = 0
        return 1

    _net_rounds += 1
    _net_total += points

    if _net_rounds >= 15 and (_net_total / _net_rounds) < 1.2:
        return -1

    if opp_answer == 0 and points == 0:
        _net_punish = 2

    if _net_punish > 0:
        my_answer = 0
        _net_punish -= 1
    else:
        my_answer = 1 if opp_answer == 1 else 0

    if my_answer == _net_last_my_answer:
        _net_repeat += 1
    else:
        _net_repeat = 1

    if _net_repeat >= 5:
        my_answer = 1 - my_answer
        _net_repeat = 1

    _net_last_my_answer = my_answer
    return my_answer



# Chain mode

_chain_state = {}
_chain_global_last = 1
_chain_global_repeat = 1


def Kurin_V_S_chain(opp_name: str, opp_answer: int, points: int):
    global _chain_global_last, _chain_global_repeat

    if opp_name not in _chain_state:
        _chain_state[opp_name] = {"last": 1, "repeat": 1, "punish": 0}

    state = _chain_state[opp_name]

    if opp_answer == -1:
        state["last"] = 1
        state["repeat"] = 1
        state["punish"] = 0
        my_answer = 1
    else:
        if opp_answer == 0 and points == 0:
            state["punish"] = 2

    if state["punish"] > 0:
        my_answer = 0
        state["punish"] -= 1
    else:
        my_answer = 1 if opp_answer == 1 else 0

    if my_answer == state["last"]:
        state["repeat"] += 1
    else:
        state["repeat"] = 1

    if state["repeat"] >= 5:
        my_answer = 1 - my_answer
        state["repeat"] = 1

    state["last"] = my_answer

    return my_answer