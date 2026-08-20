from config import settings
from llm_clients.base_client import BaseLLMClient


def get_orchestrator(llm: BaseLLMClient):
    method = settings.COMMUNICATION_METHOD.lower()

    if method == "pipeline":
        from orchestrators.pipeline import PipelineOrchestrator
        return PipelineOrchestrator(llm)

    if method == "centralized_planner":
        from orchestrators.centralized_planner import CentralizedPlannerOrchestrator
        return CentralizedPlannerOrchestrator(llm)

    if method == "peer_to_peer":
        from orchestrators.peer_to_peer import PeerToPeerOrchestrator
        return PeerToPeerOrchestrator(llm)

    raise ValueError(f"Unknown COMMUNICATION_METHOD: {method}. Expected: pipeline | centralized_planner | peer_to_peer")
