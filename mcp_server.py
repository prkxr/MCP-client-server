from mcp.server.fastmcp import FastMCP
from pydantic import Field
from mcp.server.fastmcp.prompts import base

mcp = FastMCP("DocumentMCP")

docs = {
    "deposition.md": "Testimony of Angela Smith.",
    "report.pdf": "This document details 20m condenser tower report.",
    "financials.docx": "Project budget and expenses.",
}


@mcp.tool(
        name = "read_doc_contents",
        description = "Reads the contents of a document and return as a string"
)
def read_doc(
    doc_id: str = Field(description = "ID of the document to read")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with doc_id {doc_id} not found")
    return docs[doc_id]


@mcp.tool(
        name = "edit_document",
        description = "Edit documents by replacing a string in the documents content with a new string"
)
def edit_document(
    doc_id: str = Field(description="Id of the document that will be edited"),
    old_str: str = Field(description="The text to replace. Must match exactly, including whitespace."),
    new_str: str = Field(description="The new text to insert in place of the old text.")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    
    docs[doc_id] = docs[doc_id].replace(old_str, new_str)


@mcp.resource("docs://documents",mime_type = "application/json")
def list_docs() -> list[str]:
    return list(docs.keys())


@mcp.resource("docs://documents/{doc_id}",mime_type = "text/plain")
def get_doc(doc_id: str) -> str:
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    return docs[doc_id]


@mcp.prompt(
        name = "format",
        description = "Writes down the contents of the file in markdown format"
)
def format_doc(doc_id: str = Field(description = "ID of the document to format")) -> list[base.Message]:
    prompt = f"""
    Your goal is to reformat a document to be written with markdown syntax,
    The ID of the document you need to reformat is :
    <document_id>
    {doc_id}
    <document_id>
    Add in headers, bullet points, tables etc as necessary. Use the 'edit_document' tool to edit the document"""
    return[
        base.UserMessage(prompt)
    ]


if __name__ == "__main__":
    mcp.run(transport="stdio")