from __future__ import annotations

from collections import UserList
from collections.abc import Iterable
from copy import copy, deepcopy
from io import SEEK_CUR
from typing import Any, Self, cast, TYPE_CHECKING

from pcffont.format import PcfTableFormat, GLYPH_PAD_OPTIONS
from pcffont.header import PcfHeader
from pcffont.tables.table import PcfTable
from pcffont.utils.stream import Stream

if TYPE_CHECKING:
    from pcffont.font import PcfFont


def _swap_bytes(data: bytearray, scan_unit: int) -> None:
    if scan_unit <= 1:
        return

    for i in range(0, len(data) // scan_unit * scan_unit, scan_unit):
        for j in range(scan_unit // 2):
            left = i + j
            right = i + scan_unit - 1 - j
            data[left], data[right] = data[right], data[left]


class PcfBitmaps(UserList[list[list[int]]], PcfTable):
    @classmethod
    def parse(cls, stream: Stream, header: PcfHeader, font: PcfFont) -> Self:
        table_format = header.read_and_check_table_format(stream)

        glyph_count = stream.read_uint32(table_format.ms_byte_first)
        bitmap_offsets = stream.read_uint32_list(glyph_count, table_format.ms_byte_first)
        stream.seek(16, SEEK_CUR)  # bitmaps_size_configs
        bitmaps_start = stream.tell()

        bitmaps = cls(table_format=table_format)
        for bitmap_offset, metric in zip(bitmap_offsets, font.metrics, strict=True):
            bitmap_row_size = (metric.width + table_format.glyph_pad * 8 - 1) // (table_format.glyph_pad * 8) * table_format.glyph_pad

            stream.seek(bitmaps_start + bitmap_offset)
            bitmap_data = bytearray(stream.read(bitmap_row_size * metric.height))

            if table_format.ms_byte_first != table_format.ms_bit_first:
                _swap_bytes(bitmap_data, table_format.scan_unit)

            bitmap = []
            for y in range(metric.height):
                bitmap_row = []
                for i in range(bitmap_row_size):
                    b = bitmap_data[y * bitmap_row_size + i]
                    for shift in (range(7, -1, -1) if table_format.ms_bit_first else range(8)):
                        bitmap_row.append((b >> shift) & 1)
                if len(bitmap_row) > metric.width:
                    del bitmap_row[metric.width:]
                bitmap.append(bitmap_row)
            bitmaps.append(bitmap)
        return bitmaps

    table_format: PcfTableFormat

    def __init__(
            self,
            bitmaps: Iterable[list[list[int]]] | None = None,
            table_format: PcfTableFormat = PcfTableFormat.DEFAULT,
    ) -> None:
        super().__init__(bitmaps)
        self.table_format = table_format

    def __repr__(self) -> str:
        return object.__repr__(self)

    def __copy__(self) -> Self:
        return cast(type[Self], type(self))(
            self,
            self.table_format,
        )

    def __deepcopy__(self, memo: dict[int, Any]) -> Self:
        return cast(type[Self], type(self))(
            ([bitmap_row.copy() for bitmap_row in bitmap] for bitmap in self),
            self.table_format,
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, PcfBitmaps):
            return NotImplemented
        return (self.table_format == other.table_format and
                super().__eq__(other))

    def dump(self, stream: Stream, table_offset: int, font: PcfFont) -> int:
        glyph_count = len(self)

        bitmaps_start = table_offset + 4 + 4 + 4 * glyph_count + 4 * 4
        bitmaps_size = 0
        bitmap_offsets = []
        bitmaps_size_configs = [0, 0, 0, 0]
        stream.seek(bitmaps_start)
        for bitmap, metric in zip(self, font.metrics, strict=True):
            for glyph_pad_index, glyph_pad in enumerate(GLYPH_PAD_OPTIONS):
                bitmaps_size_configs[glyph_pad_index] += (metric.width + glyph_pad * 8 - 1) // (glyph_pad * 8) * glyph_pad * metric.height

            bitmap_row_size = (metric.width + self.table_format.glyph_pad * 8 - 1) // (self.table_format.glyph_pad * 8) * self.table_format.glyph_pad

            bitmap_data = bytearray()
            for y in range(metric.height):
                if y >= len(bitmap):
                    bitmap_data.extend(b'\x00' * bitmap_row_size)
                    continue

                bitmap_row = bitmap[y]
                width_limit = min(len(bitmap_row), metric.width)
                for i in range(bitmap_row_size):
                    b = 0
                    for shift in (range(8) if self.table_format.ms_bit_first else range(7, -1, -1)):
                        pixel_index = i * 8 + shift
                        pixel = 1 if pixel_index < width_limit and bitmap_row[pixel_index] != 0 else 0
                        b = (b << 1) | pixel
                    bitmap_data.append(b)

            if self.table_format.ms_byte_first != self.table_format.ms_bit_first:
                _swap_bytes(bitmap_data, self.table_format.scan_unit)

            bitmap_offsets.append(bitmaps_size)
            bitmaps_size += stream.write(bitmap_data)

        stream.seek(table_offset)
        stream.write_uint32(self.table_format)
        stream.write_uint32(glyph_count, self.table_format.ms_byte_first)
        stream.write_uint32_list(bitmap_offsets, self.table_format.ms_byte_first)
        stream.write_uint32_list(bitmaps_size_configs, self.table_format.ms_byte_first)
        stream.seek(bitmaps_size, SEEK_CUR)
        stream.align_to_4_bytes()

        table_size = stream.tell() - table_offset
        return table_size

    def copy(self) -> Self:
        return copy(self)

    def deepcopy(self) -> Self:
        return deepcopy(self)
