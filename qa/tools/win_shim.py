"""Windows: keep pytest-socket from blocking the socket pair asyncio needs."""
import pytest

_main = pytest.main


class _AllowSockets:
    # Patched after pytest has loaded its plugins: importing pytest_socket earlier raises PytestAssertRewriteWarning.
    def pytest_configure(self):
        import pytest_socket

        pytest_socket.disable_socket = lambda *a, **k: None
        pytest_socket.socket_allow_hosts = lambda *a, **k: None


pytest.main = lambda args=None, plugins=None: _main(args, [*(plugins or []), _AllowSockets()])
