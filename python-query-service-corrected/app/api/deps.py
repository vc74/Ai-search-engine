from fastapi import Request


def get_pipeline(request: Request):
    return request.app.state.pipeline


def get_orchestrator(request: Request):
    return request.app.state.orchestrator


def get_discovery(request: Request):
    return request.app.state.discovery
