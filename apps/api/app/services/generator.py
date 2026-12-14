import hashlib, io, json, re, zipfile
from app.models import ExtensionProject

def _identifier(value: str) -> str:
    value = re.sub(r"[^a-zA-Z0-9_]", "_", value)
    return (f"tool_{value}" if not value or value[0].isdigit() else value).lower()

def build_mcp_package(project: ExtensionProject) -> tuple[bytes, str]:
    functions = []
    for cap in project.capabilities:
        name = _identifier(cap.name)
        desc = json.dumps(cap.description)
        functions.append(f'@mcp.tool(description={desc})\nasync def {name}() -> dict:\n    """Generated stub; implement the capability."""\n    return {{"status": "not_implemented", "capability": "{name}"}}\n')
    if not functions:
        functions.append('@mcp.tool()\nasync def health() -> dict:\n    """Check generated server health."""\n    return {"status": "ok"}\n')
    server = 'from mcp.server.fastmcp import FastMCP\n\n' + f'mcp = FastMCP({json.dumps(project.name)})\n\n' + "\n".join(functions) + '\nif __name__ == "__main__":\n    mcp.run()\n'
    manifest = {"name": project.name, "slug": project.slug, "target": project.target_type, "protocol": "MCP", "capabilities": [{"name": c.name, "description": c.description, "inputSchema": c.input_schema} for c in project.capabilities], "generated_logic_is_stub": True, "security_review_required": True}
    readme = f"# {project.name}\n\n{project.description}\n\nInstall requirements, review and implement server.py, then run python server.py. Configure authentication and authorization before exposing the server.\n"
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("server.py", server)
        z.writestr("manifest.json", json.dumps(manifest, indent=2))
        z.writestr("requirements.txt", "mcp>=1.0,<2\n")
        z.writestr("README.md", readme)
    data = buf.getvalue()
    return data, hashlib.sha256(data).hexdigest()
