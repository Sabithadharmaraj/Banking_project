import json

data = [
    {"cust_ID": 20006, "tran_type": "D", "dot": "10-Jan-2026", "amt": 5000},
    {"cust_ID": 20006, "tran_type": "W", "dot": "15-Jan-2026", "amt": 2000},
    {"cust_ID": 20006, "tran_type": "D", "dot": "20-Jan-2026", "amt": 3000},
    {"cust_ID": 20006, "tran_type": "W", "dot": "25-Jan-2026", "amt": 1500},
    {"cust_ID": 20006, "tran_type": "D", "dot": "27-Jan-2026", "amt": 7000},

    {"cust_ID": 20007, "tran_type": "D", "dot": "05-Jan-2026", "amt": 10000},
    {"cust_ID": 20008, "tran_type": "W", "dot": "12-Jan-2026", "amt": 2500},
    
    {"cust_ID": 30001, "tran_type": "D", "dot": "01-Feb-2026", "amt": 8000},
    {"cust_ID": 30001, "tran_type": "W", "dot": "05-Feb-2026", "amt": 2000},
    {"cust_ID": 30002, "tran_type": "D", "dot": "03-Feb-2026", "amt": 10000},
    {"cust_ID": 30002, "tran_type": "D", "dot": "08-Feb-2026", "amt": 104950},
    {"cust_ID": 30003, "tran_type": "W", "dot": "07-Feb-2026", "amt": 1500}
]

with open("transactions.json", "w") as file:
    json.dump(data, file, indent=4)

print("transactions.json created ✅")
