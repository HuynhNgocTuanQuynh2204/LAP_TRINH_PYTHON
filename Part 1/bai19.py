
# DFA cho identifier gồm (a, b, 1) và bắt đầu bằng chữ cái

# Bảng tra DFA
transition_table = {
    'q0': {'a': 'q1', 'b': 'q1', '1': 'dead'},
    'q1': {'a': 'q1', 'b': 'q1', '1': 'q1'},
    'dead': {'a': 'dead', 'b': 'dead', '1': 'dead'}
}

# Trạng thái bắt đầu và trạng thái chấp nhận
start_state = 'q0'
accept_state = 'q1'

def is_identifier(string):
    state = start_state
    for ch in string:
        if ch not in transition_table[state]:
            state = 'dead'
        else:
            state = transition_table[state][ch]
    return state == accept_state

# ---- Kiểm tra thử ----
test_cases = ["a", "b1", "a11b", "1a", "ba1b1", "11", "ababa"]

for s in test_cases:
    if is_identifier(s):
        print(f"{s} ✅ là identifier hợp lệ")
    else:
        print(f"{s} ❌ KHÔNG phải là identifier")
