import { FormEvent, useEffect, useState } from "react";

type Project = { id:string; name:string; slug:string; description:string; target_type:string; capabilities:{id:string;name:string;description:string}[] };
type DocumentItem = { id:string; title:string; created_at:string };
const API = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000/api/v1";

export default function App() {
  const [projects,setProjects] = useState<Project[]>([]);
  const [documents,setDocuments] = useState<DocumentItem[]>([]);
  const [health,setHealth] = useState("checking");
  const [error,setError] = useState("");
  const [name,setName] = useState("");
  const [slug,setSlug] = useState("");
  const [description,setDescription] = useState("");

  async function refresh() {
    try {
      const [h,p,d] = await Promise.all([fetch(`${API}/health`),fetch(`${API}/extensions/projects`),fetch(`${API}/knowledge`)]);
      if (!h.ok || !p.ok || !d.ok) throw new Error("API request failed");
      setHealth((await h.json()).status); setProjects(await p.json()); setDocuments(await d.json()); setError("");
    } catch(e) { setHealth("offline"); setError(e instanceof Error ? e.message : "Unable to reach API"); }
  }
  useEffect(()=>{ void refresh(); },[]);

  async function createProject(event:FormEvent) {
    event.preventDefault();
    const response=await fetch(`${API}/extensions/projects`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({name,slug,description,target_type:"mcp-python",capabilities:[]})});
    if(!response.ok){setError(await response.text());return;}
    setName("");setSlug("");setDescription("");await refresh();
  }
  async function build(project:Project) {
    const response=await fetch(`${API}/extensions/projects/${project.id}/generate`,{method:"POST"});
    if(!response.ok){setError(await response.text());return;}
    const blob=await response.blob(),url=URL.createObjectURL(blob),a=document.createElement("a");
    a.href=url;a.download=`${project.slug}-mcp.zip`;a.click();URL.revokeObjectURL(url);
  }

  return <main className="shell">
    <header><div><p className="eyebrow">IRIS / KNOWLEDGE PLATFORM</p><h1>Knowledge Studio</h1><p className="muted">Knowledge archive · MCP extension project builder</p></div><div className={health==="ok"?"status good":"status"}>● API {health}</div></header>
    {error&&<div className="error">{error}</div>}
    <section className="metrics"><article><span>Extension projects</span><strong>{projects.length}</strong></article><article><span>Knowledge records</span><strong>{documents.length}</strong></article><article><span>Generator target</span><strong>MCP / Python</strong></article></section>
    <section className="grid">
      <article className="panel"><p className="eyebrow">BUILDER</p><h2>New MCP project</h2>
        <form onSubmit={createProject}>
          <label>Project name<input required value={name} onChange={e=>setName(e.target.value)} placeholder="My assistant tools"/></label>
          <label>Project slug<input required pattern="[a-z0-9]+(-[a-z0-9]+)*" value={slug} onChange={e=>setSlug(e.target.value)} placeholder="my-assistant-tools"/></label>
          <label>Description<textarea value={description} onChange={e=>setDescription(e.target.value)}/></label>
          <button>Create project</button>
        </form>
      </article>
      <article className="panel"><p className="eyebrow">KNOWLEDGE</p><h2>Recent records</h2>
        {documents.length===0?<p className="muted">No records yet. The knowledge API is ready for ingestion.</p>:<ul>{documents.slice(0,8).map(d=><li key={d.id}><strong>{d.title}</strong><small>{new Date(d.created_at).toLocaleString()}</small></li>)}</ul>}
      </article>
    </section>
    <section className="panel"><div className="panel-head"><div><p className="eyebrow">MCP EXTENSION GENERATOR</p><h2>Projects</h2></div><button className="secondary" onClick={()=>void refresh()}>Refresh</button></div>
      {projects.length===0?<p className="muted">Create a project to generate a downloadable MCP server starter package.</p>:projects.map(p=><div className="project" key={p.id}><div><strong>{p.name}</strong><small>{p.slug} · {p.target_type} · {p.capabilities.length} capabilities</small></div><button onClick={()=>void build(p)}>Build ZIP</button></div>)}
    </section>
    <footer>Development scaffold only · No ChatGPT installation or production deployment has been performed.</footer>
  </main>;
}
