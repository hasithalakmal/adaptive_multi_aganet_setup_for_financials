from typing import Optional
from config import settings
from llm_clients.base_client import BaseLLMClient


def get_orchestrator(llm: BaseLLMClient, communication_method: Optional[str] = None):
    method = (communication_method or settings.COMMUNICATION_METHOD).lower()

    if method == "pipeline":
        from orchestrators.pipeline import PipelineOrchestrator
        return PipelineOrchestrator(llm)

    if method in ("centralized_planner", "planner"):
        from orchestrators.centralized_planner import CentralizedPlannerOrchestrator
        return CentralizedPlannerOrchestrator(llm)

    if method in ("peer_to_peer", "p2p"):
        from orchestrators.peer_to_peer import PeerToPeerOrchestrator
        return PeerToPeerOrchestrator(llm)

    raise ValueError(
        f"Unknown communication_method: {method}. "
        f"Expected: pipeline | centralized_planner | planner | peer_to_peer | p2p"
    )
