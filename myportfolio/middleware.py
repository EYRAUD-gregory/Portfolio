from django.conf import settings
from django.utils.deprecation import MiddlewareMixin


class ContentSecurityPolicyMiddleware(MiddlewareMixin):
    """Pose l'en-tête Content-Security-Policy décrit par SECURE_CSP. Intégré à Django à partir de la 6.0."""

    def __init__(self, get_response):
        super().__init__(get_response)
        self.policy = '; '.join(
            f"{directive} {' '.join(sources)}" for directive, sources in settings.SECURE_CSP.items())

    def process_response(self, request, response):
        # Les pages de débogage de Django ont leurs styles et leurs scripts dans le HTML : illisibles sans eux
        if settings.DEBUG and response.status_code in (404, 500):
            return response
        response.headers.setdefault('Content-Security-Policy', self.policy)
        return response
