from amaranth_types import HasElaborate, TopLevelPorts
from ..hdl._ast import SignalDict
from ..hdl._ir import Design, Fragment

__all__ = ["convert", "convert_fragment"]

def convert_fragment(
    fragment: Fragment | Design, ports: TopLevelPorts = ..., name: str = ..., *, emit_src: bool = ..., **kwargs
) -> tuple[str, SignalDict]: ...
def convert(
    elaboratable: HasElaborate,
    name: str = ...,
    platform=...,
    *,
    ports: TopLevelPorts | None = ...,
    emit_src: bool = ...,
    **kwargs,
) -> str: ...
