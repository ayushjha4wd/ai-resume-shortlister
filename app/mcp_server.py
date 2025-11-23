from typing import List, Dict

from mcp.server.fastmcp import FastMCP  # from modelcontextprotocol package
from app.services.scoring import score_resume, shortlist_resumes

mcp = FastMCP(
    "AI Resume Shortlister",
    json_output=True,
    stateless_http=True,
)


@mcp.tool()
def mcp_score_resume(resume_text: str, job_description: str) -> Dict:
    """
    Score a single resume against a job description.
    """
    return score_resume(resume_text, job_description)


@mcp.tool()
def mcp_shortlist_resumes(
    resumes: List[str],
    job_description: str,
    top_k: int = 5,
) -> List[Dict]:
    """
    Rank multiple resumes for a job description and return top_k.
    """
    return shortlist_resumes(resumes, job_description, top_k)


if __name__ == "__main__":
    # For local MCP over stdio (Claude Desktop, etc.)
    mcp.run()
