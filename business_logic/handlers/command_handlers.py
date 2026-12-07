from typing import Callable
from business_logic.domain.commands import Command, CreateOrderCommand, CancelOrderCommand
from business_logic.service_layer.uow import AbstractUnitOfWork
from business_logic.service_layer.use_cases import OrderService, AllocationService, InventoryItemService


def create_order_handler(cmd: CreateOrderCommand, uow: AbstractUnitOfWork):
    with uow:
        order_service = OrderService(cmd.person_id, uow)
        inventory_item_service = InventoryItemService(uow)
        allocation_service = AllocationService(uow, inventory_item_service)

        order = order_service.place_order()
        allocation_service.place_allocation(order)

        uow.commit()


def cancel_order_handler(cmd: CancelOrderCommand, uow: AbstractUnitOfWork):
    with uow:
        order = OrderService(cmd.person_id, uow)
        order.cancel_order(cmd.order_id)
        uow.commit()


COMMAND_HANDLERS: dict[type[Command], Callable] = {
    CreateOrderCommand: create_order_handler,
    CancelOrderCommand: cancel_order_handler,
}