from typing import TypedDict, Annotated, List, Optional
import operator

class ResearchState(TypedDict):
    query:           str                               # what we're researching (set once)
    search_results:  Annotated[List[str], operator.add] # APPENDED, not replaced
    draft:           str                               # working draft (overwritten each rewrite)
    review_feedback: str                               # what the reviewer wants improved
    revision_count:  int                              # iteration counter — prevents infinite loops
    final_report:    Optional[str]                    # None until we're satisfied