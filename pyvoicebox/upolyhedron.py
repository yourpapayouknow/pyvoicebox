
from ._bridge import call_matlab_function

def upolyhedron(*args, nout=1, **kwargs):
    return call_matlab_function('upolyhedron', *args, nout=nout, **kwargs)
