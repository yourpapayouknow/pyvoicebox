
from ._bridge import call_matlab_function

def pow2cep(*args, nout=1, **kwargs):
    return call_matlab_function('pow2cep', *args, nout=nout, **kwargs)
