
from __future__ import annotations
from pathlib import Path

def _matlab_root() -> Path:
    return Path(__file__).resolve().parent / "matlab_src"

def call_matlab_function(func_name, *args, nout=1, **kwargs):
    try:
        from oct2py import Oct2Py
    except Exception as e:
        raise RuntimeError("oct2py is required. Install requirements and GNU Octave.") from e
    with Oct2Py() as oc:
        oc.addpath(str(_matlab_root()))
        return oc.feval(func_name, *args, nout=nout)
