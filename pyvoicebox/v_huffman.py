
from ._bridge import call_matlab_function

def v_huffman(*args, nout=1, **kwargs):
    return call_matlab_function('v_huffman', *args, nout=nout, **kwargs)
