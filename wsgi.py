"""WSGI entrypoint (cobra-service.py has a hyphen and cannot be imported directly)."""
import importlib.util
import pathlib

_spec = importlib.util.spec_from_file_location(
    "cobra_service", pathlib.Path(__file__).with_name("cobra-service.py")
)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
app = _mod.app
