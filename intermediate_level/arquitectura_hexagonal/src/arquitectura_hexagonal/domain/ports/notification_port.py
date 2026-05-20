"""
Notification port.
"""

from typing import Protocol


class NotificationPort(
    Protocol,
):
    """
    Puerto notificaciones.
    """

    def send(
        self,
        message: str,
    ) -> None:
        """
        Envía notificación.
        """
