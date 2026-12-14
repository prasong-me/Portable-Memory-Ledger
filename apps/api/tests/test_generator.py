from types import SimpleNamespace
from app.services.generator import build_mcp_package

def test_generator_returns_zip_and_digest():
    project = SimpleNamespace(name="Example MCP", slug="example-mcp", description="Test", target_type="mcp-python", capabilities=[])
    package, digest = build_mcp_package(project)
    assert package[:2] == b"PK"
    assert len(digest) == 64
