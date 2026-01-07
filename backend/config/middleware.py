"""
Middleware para Logging Estruturado de Requisições
Registra todas as requisições HTTP com contexto estruturado
"""
import time
import structlog
from django.utils.deprecation import MiddlewareMixin

logger = structlog.get_logger(__name__)


class RequestLoggingMiddleware(MiddlewareMixin):
    """
    Middleware para logging estruturado de requisições HTTP.
    
    Registra:
    - Método HTTP
    - Path
    - Status code
    - Tempo de resposta
    - IP do cliente
    - User agent (opcional)
    """
    
    def process_request(self, request):
        """Registra início da requisição"""
        request._start_time = time.time()
        return None
    
    def process_response(self, request, response):
        """Registra resposta com métricas"""
        # Calcula tempo de resposta
        duration = None
        if hasattr(request, '_start_time'):
            duration = (time.time() - request._start_time) * 1000  # em ms
        
        # Extrai informações da requisição
        log_data = {
            'method': request.method,
            'path': request.path,
            'status_code': response.status_code,
            'duration_ms': round(duration, 2) if duration else None,
            'client_ip': self._get_client_ip(request),
        }
        
        # Adiciona query params se existirem
        if request.GET:
            log_data['query_params'] = dict(request.GET)
        
        # Log baseado no status code
        if response.status_code >= 500:
            logger.error("http_request", **log_data, exc_info=True)
        elif response.status_code >= 400:
            logger.warning("http_request", **log_data)
        else:
            logger.info("http_request", **log_data)
        
        return response
    
    def _get_client_ip(self, request):
        """Extrai IP real do cliente (considera proxies)"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip



