"""Conceptual USB shutdown model. Host-only; no USB I/O or device access."""
from dataclasses import dataclass
from enum import Enum


class State(str, Enum):
    RUNNING = "running"
    SHUTDOWN_REQUESTED = "shutdown_requested"
    SERVICES_STOPPING = "services_stopping"
    USB_QUIESCING = "usb_quiescing"
    POWERED_OFF = "powered_off"


@dataclass
class Model:
    state: State = State.RUNNING

    @property
    def transport_available(self) -> bool:
        # Illustrative assumption only; not a Switch measurement.
        return self.state in {
            State.RUNNING,
            State.SHUTDOWN_REQUESTED,
            State.SERVICES_STOPPING,
        }

    @property
    def command_handler_available(self) -> bool:
        # The modeled OS command handler exits before transport teardown.
        return self.state in {State.RUNNING, State.SHUTDOWN_REQUESTED}

    def receive_data(self, payload: bytes) -> str:
        if not self.transport_available:
            return "rejected: transport unavailable"
        if not self.command_handler_available:
            return "received: no application handler"
        if not payload:
            return "received: empty payload"
        return "received: data only; no execution"

    def authorize_boot_image(self, signature_valid: bool) -> bool:
        # Receipt of bytes is never treated as boot authorization.
        return bool(signature_valid)

    def advance(self) -> None:
        order = [
            State.RUNNING,
            State.SHUTDOWN_REQUESTED,
            State.SERVICES_STOPPING,
            State.USB_QUIESCING,
            State.POWERED_OFF,
        ]
        index = order.index(self.state)
        if index < len(order) - 1:
            self.state = order[index + 1]


def main() -> None:
    model = Model()
    print("USB shutdown model (illustrative; not Switch hardware)")
    while True:
        print(
            f"{model.state.value:20} "
            f"transport={model.transport_available!s:5} "
            f"handler={model.command_handler_available!s:5} "
            f"data={model.receive_data(b'demo')}"
        )
        if model.state is State.POWERED_OFF:
            break
        model.advance()
    print("Unsigned boot image authorized:", model.authorize_boot_image(False))
    print("Signed boot image authorized:", model.authorize_boot_image(True))


if __name__ == "__main__":
    main()
