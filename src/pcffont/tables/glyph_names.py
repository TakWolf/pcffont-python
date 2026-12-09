from __future__ import annotations

from collections import UserList
from collections.abc import Iterable
from copy import copy, deepcopy
from io import SEEK_CUR
from typing import Any, Self, cast, TYPE_CHECKING

from pcffont.format import PcfTableFormat
from pcffont.header import PcfHeader
from pcffont.tables.table import PcfTable
from pcffont.utils.stream import Stream

if TYPE_CHECKING:
    from pcffont.font import PcfFont


class PcfGlyphNames(UserList[str], PcfTable):
    @classmethod
    def parse(cls, stream: Stream, header: PcfHeader, font: PcfFont) -> Self:
        table_format = header.read_and_check_table_format(stream)

        glyph_count = stream.read_uint32(table_format.ms_byte_first)
        name_offsets = stream.read_uint32_list(glyph_count, table_format.ms_byte_first)
        stream.seek(4, SEEK_CUR)  # strings_size
        strings_start = stream.tell()

        names = cls(table_format=table_format)
        for name_offset in name_offsets:
            stream.seek(strings_start + name_offset)
            name = stream.read_string()
            names.append(name)
        return names

    table_format: PcfTableFormat

    def __init__(
            self,
            names: Iterable[str] | None = None,
            table_format: PcfTableFormat = PcfTableFormat.DEFAULT,
    ) -> None:
        super().__init__(names)
        self.table_format = table_format

    def __repr__(self) -> str:
        return object.__repr__(self)

    def __copy__(self) -> Self:
        return cast(type[Self], type(self))(
            self.data,
            self.table_format,
        )

    def __deepcopy__(self, memo: dict[int, Any]) -> Self:
        return copy(self)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, PcfGlyphNames):
            return NotImplemented
        return (self.table_format == other.table_format and
                super().__eq__(other))

    def dump(self, stream: Stream, table_offset: int, font: PcfFont) -> int:
        glyph_count = len(self)

        strings_start = table_offset + 4 + 4 + 4 * glyph_count + 4
        strings_size = 0
        name_offsets = []
        stream.seek(strings_start)
        for name in self:
            name_offsets.append(strings_size)
            strings_size += stream.write_string(name)

        stream.seek(table_offset)
        stream.write_uint32(self.table_format)
        stream.write_uint32(glyph_count, self.table_format.ms_byte_first)
        stream.write_uint32_list(name_offsets, self.table_format.ms_byte_first)
        stream.write_uint32(strings_size, self.table_format.ms_byte_first)
        stream.seek(strings_size, SEEK_CUR)
        stream.align_to_4_bytes()

        table_size = stream.tell() - table_offset
        return table_size

    def copy(self) -> Self:
        return copy(self)

    def deepcopy(self) -> Self:
        return deepcopy(self)
