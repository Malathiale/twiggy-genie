import os; os.environ["DB"] = ":memory:"
import main as m
uid = m.get("t:" + m.new_user({"diet": "veg", "allergens": ["peanuts"], "city": "Bengaluru", "budget": 500}))
def fails(n, a):
    try: m.call(uid, n, a); return False
    except m.Bad: return True
found = m.call(uid, "search_restaurants", {"max_price": 300})["restaurants"]
dish = found[0]["matches"][0]
assert dish["veg_type"] == "veg" and "peanut" not in dish["allergens"]
assert fails("place_order", {"confirmation_id": "fake"})
m.call(uid, "add_to_cart", {"dish_id": dish["id"]})
old = m.call(uid, "preview_order", {})["confirmation_id"]
m.call(uid, "add_to_cart", {"dish_id": dish["id"], "quantity": 2})
assert fails("place_order", {"confirmation_id": old}), "changed cart must invalidate"
assert fails("preview_order", {"max_total": 1})
new = m.call(uid, "preview_order", {})["confirmation_id"] if m.view_cart(m.get("u:" + uid))["total"] <= 500 else None
if new: assert m.call(uid, "place_order", {"confirmation_id": new})["status"] == "PLACED" and fails("place_order", {"confirmation_id": new})
nonveg = next(d for d in m.D.values() if d["veg_type"] == "nonveg")
assert fails("add_to_cart", {"dish_id": nonveg["id"]})
print("All tests passed")
