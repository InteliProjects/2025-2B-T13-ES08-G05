class ValidationError(Exception):
    """Erro relacionado aos dados recebidos antes da persistência."""


class SharePointSyncError(Exception):
    """Erro de comunicação ou consistência com o SharePoint."""


class IndicatorDriftError(Exception):
    """Erro disparado ao detectar divergência entre SharePoint e planilha original."""


class AuditLogError(Exception):
    """Erro ao persistir informações na lista de auditoria."""


class NotificationDeliveryError(Exception):
    """Erro durante o envio das notificações automáticas."""


__all__ = [
    "ValidationError",
    "SharePointSyncError",
    "IndicatorDriftError",
    "AuditLogError",
    "NotificationDeliveryError",
]
