from typing import Iterable

from attrs import Factory, define

from quicktree.interval import Interval
from quicktree.tree import IntervalTree


@define
class NaiveTree[T](IntervalTree[T]):
    """Slow list implementation for test driving ideas"""

    intervals: list[Interval[T]] = Factory(list)
    """List of intervals"""

    def add(self, *items: Interval[T]):
        self.intervals.extend(items)

    def at(self, time: float) -> Iterable[Interval[T]]:
        for I in self.intervals:
            if I.a <= time < I.b:
                yield I

    def cross(self, A: float, B: float) -> Iterable[Interval[T]]:
        for I in self.intervals:
            if (I.a <= B) and (A <= I.b):
                yield I

    def inside(self, A: float, B: float) -> Iterable[Interval[T]]:
        for i in self.intervals:
            if (i.a >= A) and (i.b <= B):
                yield i
