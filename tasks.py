tasks = [
  {"title": "Draft report", "done": True},
  {"title": "Send invoice", "done": False},
]

def list_tasks():
  return [t["title"] for t in tasks]


def get_pending_tasks():
  return [t["title"] for t in tasks if not t["done"]]
