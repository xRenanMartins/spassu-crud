"""
Configuração de Logging Estruturado
Usa structlog para logs estruturados em formato JSON
"""
import structlog
import logging
import sys
from typing import Any


def configure_logging():
    """
    Configura logging estruturado com structlog.
    Logs são formatados em JSON para facilitar parsing e análise.
    """
    # Configurar structlog
    structlog.configure(
        processors=[
            structlog.contextvars.merge_contextvars,  # Adiciona contexto
            structlog.processors.add_log_level,       # Adiciona nível de log
            structlog.processors.TimeStamper(fmt="iso"),  # Timestamp ISO
            structlog.processors.StackInfoRenderer(),  # Stack trace em erros
            structlog.processors.format_exc_info,     # Formata exceções
            structlog.processors.JSONRenderer()       # Saída em JSON
        ],
        wrapper_class=structlog.make_filtering_bound_logger(logging.INFO),
        context_class=dict,
        logger_factory=structlog.PrintLoggerFactory(),
        cache_logger_on_first_use=True,
    )
    
    # Configurar logging padrão do Python
    logging.basicConfig(
        format="%(message)s",
        stream=sys.stdout,
        level=logging.INFO,
    )


def get_logger(name: str) -> structlog.BoundLogger:
    """
    Retorna um logger estruturado configurado.
    
    Uso:
        logger = get_logger(__name__)
        logger.info("evento", product_id=123, action="create")
    """
    return structlog.get_logger(name)



