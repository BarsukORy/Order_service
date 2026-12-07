from business_logic.domain.commands import CreateOrderCommand, CancelOrderCommand
from container import Container


def place_order_command(person_id):
    message_bus = Container.create_message_bus()
    message_bus.handle(CreateOrderCommand(person_id))


def cancel_order_command(person_id, order_id):
    message_bus = Container.create_message_bus()
    message_bus.handle(CancelOrderCommand(person_id, order_id))