from mcp.server.fastmcp import FastMCP
from app.services.scoring import score_resume, shortlist_resumes

mcp = FastMCP("AI-Resume-Shortlister", json_output=True)

@mcp.tool()
def mcp_score_resume(resume_text: str, job_description: str):
    return score_resume(resume_text, job_description)

@mcp.tool()
def mcp_shortlist_resumes(resumes: list, job_description: str, top_k: int = 5):
    return shortlist_resumes(resumes, job_description, top_k)

if __name__ == "__main__":
    mcp.run()
