from business_logic.handlers import command_handlers, event_handlers
from business_logic.service_layer import message_bus
from django_app import django_uow


class Container:

    def __init__(self):
        pass

    @staticmethod
    def create_message_bus():
        uow = django_uow.DjangoUnitOfWork()

        return message_bus.MessageBus(
            uow=uow,
            handlers_event=event_handlers.EVENT_HANDLERS,
            handlers_command=command_handlers.COMMAND_HANDLERS,
        )