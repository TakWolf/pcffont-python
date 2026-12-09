from __future__ import annotations

from collections import UserList
from collections.abc import Iterable
from copy import copy, deepcopy
from typing import Any, Self, cast, TYPE_CHECKING

from pcffont.format import PcfTableFormat
from pcffont.header import PcfHeader
from pcffont.metric import PcfMetric
from pcffont.tables.table import PcfTable
from pcffont.utils.stream import Stream

if TYPE_CHECKING:
    from pcffont.font import PcfFont


class PcfMetrics(UserList[PcfMetric], PcfTable):
    @classmethod
    def parse(cls, stream: Stream, header: PcfHeader, font: PcfFont) -> Self:
        table_format = header.read_and_check_table_format(stream)

        if table_format.compressed_metrics:
            glyph_count = stream.read_uint16(table_format.ms_byte_first)
        else:
            glyph_count = stream.read_uint32(table_format.ms_byte_first)

        metrics = cls(table_format=table_format)
        for _ in range(glyph_count):
            metric = PcfMetric.parse(stream, table_format.ms_byte_first, table_format.compressed_metrics)
            metrics.append(metric)
        return metrics

    table_format: PcfTableFormat

    def __init__(
            self,
            metrics: Iterable[PcfMetric] | None = None,
            table_format: PcfTableFormat = PcfTableFormat.DEFAULT,
    ) -> None:
        super().__init__(metrics)
        self.table_format = table_format

    def __repr__(self) -> str:
        return object.__repr__(self)

    def __copy__(self) -> Self:
        return cast(type[Self], type(self))(
            self.data,
            self.table_format,
        )

    def __deepcopy__(self, memo: dict[int, Any]) -> Self:
        return cast(type[Self], type(self))(
            (metric.deepcopy() for metric in self),
            self.table_format,
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, PcfMetrics):
            return NotImplemented
        return (self.table_format == other.table_format and
                super().__eq__(other))

    def dump(self, stream: Stream, table_offset: int, font: PcfFont) -> int:
        glyph_count = len(self)

        stream.seek(table_offset)
        stream.write_uint32(self.table_format)
        if self.table_format.compressed_metrics:
            stream.write_uint16(glyph_count, self.table_format.ms_byte_first)
        else:
            stream.write_uint32(glyph_count, self.table_format.ms_byte_first)
        for metric in self:
            metric.dump(stream, self.table_format.ms_byte_first, self.table_format.compressed_metrics)
        stream.align_to_4_bytes()

        table_size = stream.tell() - table_offset
        return table_size

    def copy(self) -> Self:
        return copy(self)

    def deepcopy(self) -> Self:
        return deepcopy(self)
