from __future__ import annotations

from abc import abstractmethod
from typing import Any, Protocol, Self, runtime_checkable, TYPE_CHECKING

from pcffont.format import PcfTableFormat
from pcffont.header import PcfHeader
from pcffont.utils.stream import Stream

if TYPE_CHECKING:
    from pcffont.font import PcfFont


@runtime_checkable
class PcfTable(Protocol):
    @classmethod
    @abstractmethod
    def parse(cls, stream: Stream, header: PcfHeader, font: PcfFont) -> Self:
        raise NotImplementedError()

    table_format: PcfTableFormat

    @abstractmethod
    def __copy__(self) -> Self:
        raise NotImplementedError()

    @abstractmethod
    def __deepcopy__(self, memo: dict[int, Any]) -> Self:
        raise NotImplementedError()

    @abstractmethod
    def __eq__(self, other: object) -> bool:
        raise NotImplementedError()

    @abstractmethod
    def dump(self, stream: Stream, table_offset: int, font: PcfFont) -> int:
        raise NotImplementedError()

    def copy(self) -> Self:
        raise NotImplementedError()

    def deepcopy(self) -> Self:
        raise NotImplementedError()
