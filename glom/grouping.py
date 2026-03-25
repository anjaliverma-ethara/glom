"""
Group mode
"""
import random
from boltons.typeutils import make_sentinel
from .core import glom, MODE, SKIP, STOP, TargetRegistry, Path, T, BadSpec, _MISSING
ACC_TREE = make_sentinel('ACC_TREE')
ACC_TREE.__doc__ = '\ntree of accumulators for aggregation;\nstructure roughly corresponds to the result,\nbut is not 1:1; instead the main purpose is to ensure\ndata is kept until the Group() finishes executing\n'
CUR_AGG = make_sentinel('CUR_AGG')
CUR_AGG.__doc__ = '\nthe spec which is currently performing aggregation --\nuseful for specs that want to work in either "aggregate"\nmode, or "spec" mode depending on if they are in Group mode\nor not; this sentinel in the Scope allows a spec to decide\nif it is "closest" to the Group and so should behave\nlike an aggregate, or if it is further away and so should\nhave normal spec behavior.\n'

def target_iter(target, scope):
    pass

class Group:
    """supports nesting grouping operations --
    think of a glom-style recursive boltons.iterutils.bucketize

    the "branches" of a Group spec are dicts;
    the leaves are lists, or an Aggregation object
    an Aggregation object is any object that defines the
    method agg(target, accumulator)

    For example, here we get a map of even and odd counts::

    >>> glom(range(10), Group({T % 2: T}))
    {0: 8, 1: 9}

    And here we create a `"bucketized"
    <https://boltons.readthedocs.io/en/latest/iterutils.html#boltons.iterutils.bucketize>`_
    map of even and odd numbers::

    >>> glom(range(10), Group({T % 2: [T]}))
    {0: [0, 2, 4, 6, 8], 1: [1, 3, 5, 7, 9]}

    target is the current target, accumulator is a dict
    maintained by Group mode

    unlike Iter(), Group() converts an iterable target
    into a single result; Iter() converts an iterable
    target into an iterable result

    """

    def __init__(self, spec):
        self.spec = spec

    def glomit(self, target, scope):
        pass

    def __repr__(self):
        cn = self.__class__.__name__
        return f'{cn}({self.spec!r})'

def GROUP(target, spec, scope):
    """
    Group mode dispatcher; also sentinel for current mode = group
    """
    pass

class First:
    """
    holds onto the first value

    >>> glom([1, 2, 3], Group(First()))
    1
    """
    __slots__ = ()

    def agg(self, target, tree):
        pass

    def __repr__(self):
        return '%s()' % self.__class__.__name__

class Avg:
    """
    takes the numerical average of all values;
    raises exception on non-numeric value

    >>> glom([1, 2, 3], Group(Avg()))
    2.0
    """
    __slots__ = ()

    def agg(self, target, tree):
        pass

    def __repr__(self):
        return '%s()' % self.__class__.__name__

class Max:
    """
    takes the maximum of all values;
    raises exception on values that are not comparable

    >>> glom([1, 2, 3], Group(Max()))
    3
    """
    __slots__ = ()

    def agg(self, target, tree):
        pass

    def __repr__(self):
        return '%s()' % self.__class__.__name__

class Min:
    """
    takes the minimum of all values;
    raises exception on values that are not comparable

    >>> glom([1, 2, 3], Group(Min()))
    1
    """
    __slots__ = ()

    def agg(self, target, tree):
        pass

    def __repr__(self):
        return '%s()' % self.__class__.__name__

class Sample:
    """takes a random sample of the values

    >>> glom([1, 2, 3], Group(Sample(2)))  # doctest: +SKIP
    [1, 3]
    >>> glom(range(5000), Group(Sample(2)))  # doctest: +SKIP
    [272, 2901]

    The advantage of this over :func:`random.sample` is that this can
    take an arbitrarily-sized, potentially-very-long streaming input
    and returns a fixed-size output. Note that this does not stream
    results out, so your streaming input must have finite length.
    """
    __slots__ = ('size',)

    def __init__(self, size):
        self.size = size

    def agg(self, target, tree):
        pass

    def __repr__(self):
        return f'{self.__class__.__name__}({self.size!r})'

class Limit:
    """
    Limits the number of values passed to sub-accumulator

    >>> glom([1, 2, 3], Group(Limit(2)))
    [1, 2]

    To override the default untransformed list output, set the subspec kwarg:

    >>> glom(range(10), Group(Limit(3, subspec={(lambda x: x % 2): [T]})))
    {0: [0, 2], 1: [1]}

    You can even nest Limits in other ``Group`` specs:

    >>> glom(range(10), Group(Limit(5, {(lambda x: x % 2): Limit(2)})))
    {0: [0, 2], 1: [1, 3]}

    """
    __slots__ = ('n', 'subspec')

    def __init__(self, n, subspec=_MISSING):
        if subspec is _MISSING:
            subspec = [T]
        self.n = n
        self.subspec = subspec

    def glomit(self, target, scope):
        pass

    def __repr__(self):
        return f'{self.__class__.__name__}({self.n!r}, {self.subspec!r})'