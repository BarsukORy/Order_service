from typing import Callable
from business_logic.domain.events import Event, OrderCreated, OrderAllocated


def order_created_handler(event: OrderCreated) -> None:
    print('Order created with ID: ' + event.order_id)


def order_allocated_handler(event: OrderAllocated) -> None:
    print('Order allocated with ID: ' + event.order_id)


EVENT_HANDLERS: dict[type[Event], list[Callable]] = {
    OrderCreated: [order_created_handler],
    OrderAllocated: [order_allocated_handler]
}