class EventBus:

    def __init__(self):
        self.handlers = {}

    def subscribe(self, event_type, handler):
        self.handlers.setdefault(event_type, []).append(handler)

    async def publish(self, event):

        handlers = self.handlers.get(type(event), [])

        for handler in handlers:
            await handler(event)