<<<<<<< HEAD
from django.core.management.commands.runserver import Command as RunserverCommand
import ssl
import os

class Command(RunserverCommand):
    help = 'Runs a development server with SSL'

    def handle(self, *args, **options):
        cert_path = os.path.join(os.path.dirname(__file__), 'cert.pem')
        key_path = os.path.join(os.path.dirname(__file__), 'key.pem')

        if not os.path.exists(cert_path):
            self.stdout.write("Generating SSL certificate...")
            os.system(f'openssl req -x509 -newkey rsa:4096 -nodes -out {cert_path} -keyout {key_path} -days 365 -subj "/CN=localhost"')

        options['ssl_certfile'] = cert_path
        options['ssl_keyfile'] = key_path
        super().handle(*args, **options)

    def get_handler(self, *args, **options):
        handler = super().get_handler(*args, **options)
        if options.get('ssl_certfile'):
            import socket
            from django.core.servers.basehttp import WSGIServer
            
            class SecureWSGIServer(WSGIServer):
                def server_bind(self):
                    super().server_bind()
                    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
                    context.load_cert_chain(options['ssl_certfile'], options['ssl_keyfile'])
                    self.socket = context.wrap_socket(self.socket, server_side=True)
            
            handler.httpd = SecureWSGIServer
=======
from django.core.management.commands.runserver import Command as RunserverCommand
import ssl
import os

class Command(RunserverCommand):
    help = 'Runs a development server with SSL'

    def handle(self, *args, **options):
        cert_path = os.path.join(os.path.dirname(__file__), 'cert.pem')
        key_path = os.path.join(os.path.dirname(__file__), 'key.pem')

        if not os.path.exists(cert_path):
            self.stdout.write("Generating SSL certificate...")
            os.system(f'openssl req -x509 -newkey rsa:4096 -nodes -out {cert_path} -keyout {key_path} -days 365 -subj "/CN=localhost"')

        options['ssl_certfile'] = cert_path
        options['ssl_keyfile'] = key_path
        super().handle(*args, **options)

    def get_handler(self, *args, **options):
        handler = super().get_handler(*args, **options)
        if options.get('ssl_certfile'):
            import socket
            from django.core.servers.basehttp import WSGIServer
            
            class SecureWSGIServer(WSGIServer):
                def server_bind(self):
                    super().server_bind()
                    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
                    context.load_cert_chain(options['ssl_certfile'], options['ssl_keyfile'])
                    self.socket = context.wrap_socket(self.socket, server_side=True)
            
            handler.httpd = SecureWSGIServer
>>>>>>> 57b9430e5816c836bd6f4f78c18c5285e701c536
        return handler