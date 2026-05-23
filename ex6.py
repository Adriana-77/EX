def merge_orders(web_orders, app_orders):

    result = []

    i = 0
    j = 0

    while i < len(web_orders) and j < len(app_orders):

        if web_orders[i]["time"] <= app_orders[j]["time"]:
            result.append(web_orders[i])
            i += 1
        else:
            result.append(app_orders[j])
            j += 1

    while i < len(web_orders):
        result.append(web_orders[i])
        i += 1

    while j < len(app_orders):
        result.append(app_orders[j])
        j += 1

    return result


web_orders = [
    {"id": 1, "time": 1},
    {"id": 2, "time": 3}
]

app_orders = [
    {"id": 3, "time": 2},
    {"id": 4, "time": 4}
]

print(merge_orders(web_orders, app_orders))