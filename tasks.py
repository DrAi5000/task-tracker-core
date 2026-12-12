tasks = [
  {"title": "Draft report", "done": True},
  {"title": "Send invoice", "done": False},
]

def list_tasks():
  return [t["title"] for t in tasks]


def get_pending_tasks():
  """Return tiles of all incomplete tasks.""
  return [t["title"] for t in tasks if not t["done"]]

def count_pending():
  return len(get_pending_tasks())
