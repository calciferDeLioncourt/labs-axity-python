"""
HTTP notification adapter.
"""


class HTTPNotificationAdapter:
    """
    Simula notificación HTTP.
    """

    def send(
        self,
        message: str,
    ) -> None:
        """
        Simula request HTTP.
        """

        print(
            (f"POST /notifications " f"-> {message}"),
        )
