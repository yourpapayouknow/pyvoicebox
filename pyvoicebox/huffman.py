
from ._bridge import call_matlab_function

def huffman(*args, nout=1, **kwargs):
    return call_matlab_function('huffman', *args, nout=nout, **kwargs)
