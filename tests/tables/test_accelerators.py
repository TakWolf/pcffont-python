from copy import copy, deepcopy

from pcffont import PcfTableFormat, PcfMetric, PcfAccelerators


def test_recalculate_flags_for_default_metrics() -> None:
    accelerators = PcfAccelerators(
        no_overlap=True,
        constant_metrics=True,
        terminal_font=True,
        constant_width=True,
        ink_inside=True,
    )
    accelerators.recalculate_flags()
    assert accelerators.no_overlap
    assert accelerators.constant_metrics
    assert accelerators.terminal_font
    assert accelerators.constant_width
    assert accelerators.ink_inside


def test_recalculate_flags_marks_overlap_above_minimum_bearing() -> None:
    accelerators = PcfAccelerators(
        max_overlap=5,
        min_bounds=PcfMetric(left_side_bearing=-2),
        max_bounds=PcfMetric(),
    )
    accelerators.recalculate_flags()
    assert not accelerators.no_overlap


def test_recalculate_flags_marks_no_overlap_for_negative_overlap() -> None:
    accelerators = PcfAccelerators(
        max_overlap=-1,
        min_bounds=PcfMetric(),
        max_bounds=PcfMetric(),
    )
    accelerators.recalculate_flags()
    assert accelerators.no_overlap


def test_recalculate_flags_marks_equal_bounds_as_constant_metrics() -> None:
    accelerators = PcfAccelerators(
        font_ascent=12,
        font_descent=4,
        min_bounds=PcfMetric(
            left_side_bearing=1,
            right_side_bearing=5,
            character_width=6,
            ascent=10,
            descent=3,
        ),
        max_bounds=PcfMetric(
            left_side_bearing=1,
            right_side_bearing=5,
            character_width=6,
            ascent=10,
            descent=3,
        ),
    )
    accelerators.recalculate_flags()
    assert accelerators.constant_metrics
    assert not accelerators.terminal_font
    assert accelerators.constant_width


def test_recalculate_flags_marks_full_cell_bounds_as_terminal_font() -> None:
    accelerators = PcfAccelerators(
        font_ascent=8,
        font_descent=2,
        min_bounds=PcfMetric(
            right_side_bearing=10,
            character_width=10,
            ascent=8,
            descent=2,
        ),
        max_bounds=PcfMetric(
            right_side_bearing=10,
            character_width=10,
            ascent=8,
            descent=2,
        ),
    )
    accelerators.recalculate_flags()
    assert accelerators.constant_metrics
    assert accelerators.terminal_font
    assert accelerators.constant_width


def test_recalculate_flags_clears_constant_width_for_unequal_widths() -> None:
    accelerators = PcfAccelerators(
        min_bounds=PcfMetric(character_width=5),
        max_bounds=PcfMetric(character_width=7),
    )
    accelerators.recalculate_flags()
    assert not accelerators.constant_width


def test_recalculate_flags_sets_constant_width_for_equal_widths() -> None:
    accelerators = PcfAccelerators(
        min_bounds=PcfMetric(character_width=5),
        max_bounds=PcfMetric(character_width=5),
    )
    accelerators.recalculate_flags()
    assert accelerators.constant_width


def test_recalculate_flags_marks_ink_inside_font_bounds() -> None:
    accelerators = PcfAccelerators(
        font_ascent=12,
        font_descent=5,
        min_bounds=PcfMetric(
            ascent=10,
            descent=3,
        ),
        max_bounds=PcfMetric(
            ascent=12,
            descent=5,
        ),
    )
    accelerators.recalculate_flags()
    assert accelerators.ink_inside


def test_recalculate_flags_marks_ink_outside_for_positive_overlap() -> None:
    accelerators = PcfAccelerators(
        max_overlap=1,
        min_bounds=PcfMetric(),
        max_bounds=PcfMetric(),
    )
    accelerators.recalculate_flags()
    assert not accelerators.ink_inside


def test_recalculate_flags_marks_ink_outside_for_excess_ascent() -> None:
    accelerators = PcfAccelerators(
        font_ascent=10,
        font_descent=5,
        min_bounds=PcfMetric(ascent=12),
        max_bounds=PcfMetric(ascent=12),
    )
    accelerators.recalculate_flags()
    assert not accelerators.ink_inside


def test_recalculate_flags_marks_ink_outside_for_excess_descent() -> None:
    accelerators = PcfAccelerators(
        font_ascent=10,
        font_descent=5,
        min_bounds=PcfMetric(
            ascent=8,
            descent=4,
        ),
        max_bounds=PcfMetric(
            ascent=10,
            descent=6,
        ),
    )
    accelerators.recalculate_flags()
    assert not accelerators.ink_inside


def test_recalculate_flags_marks_ink_outside_for_negative_ascent() -> None:
    accelerators = PcfAccelerators(
        font_ascent=10,
        font_descent=5,
        min_bounds=PcfMetric(ascent=-6),
        max_bounds=PcfMetric(),
    )
    accelerators.recalculate_flags()
    assert not accelerators.ink_inside


def test_recalculate_flags_clears_constant_metrics_and_terminal_font_for_unequal_bounds() -> None:
    accelerators = PcfAccelerators(
        constant_metrics=True,
        terminal_font=True,
        min_bounds=PcfMetric(left_side_bearing=1),
        max_bounds=PcfMetric(left_side_bearing=2),
    )
    accelerators.recalculate_flags()
    assert not accelerators.constant_metrics
    assert not accelerators.terminal_font


def test_copy() -> None:
    accelerators_1 = PcfAccelerators(
        table_format=PcfTableFormat.create(True, True, True, 2, 4),
        no_overlap=True,
        constant_metrics=True,
        terminal_font=True,
        constant_width=True,
        ink_inside=True,
        ink_metrics=True,
        draw_right_to_left=True,
        font_ascent=1,
        font_descent=2,
        max_overlap=4,
        min_bounds=PcfMetric(1, 2, 3, 4, 5, 6),
        max_bounds=PcfMetric(6, 5, 4, 3, 2, 1),
        ink_min_bounds=PcfMetric(7, 8, 9, 10, 11, 12),
        ink_max_bounds=PcfMetric(12, 11, 10, 9, 8, 7),
    )
    accelerators_2 = copy(accelerators_1)

    assert accelerators_1 == accelerators_2
    assert accelerators_1 is not accelerators_2
    assert accelerators_1.min_bounds is accelerators_2.min_bounds
    assert accelerators_1.max_bounds is accelerators_2.max_bounds
    assert accelerators_1.ink_min_bounds is accelerators_2.ink_min_bounds
    assert accelerators_1.ink_max_bounds is accelerators_2.ink_max_bounds


def test_deepcopy() -> None:
    accelerators_1 = PcfAccelerators(
        table_format=PcfTableFormat.create(True, True, True, 2, 4),
        no_overlap=True,
        constant_metrics=True,
        terminal_font=True,
        constant_width=True,
        ink_inside=True,
        ink_metrics=True,
        draw_right_to_left=True,
        font_ascent=1,
        font_descent=2,
        max_overlap=4,
        min_bounds=PcfMetric(1, 2, 3, 4, 5, 6),
        max_bounds=PcfMetric(6, 5, 4, 3, 2, 1),
        ink_min_bounds=PcfMetric(7, 8, 9, 10, 11, 12),
        ink_max_bounds=PcfMetric(12, 11, 10, 9, 8, 7),
    )
    accelerators_2 = deepcopy(accelerators_1)

    assert accelerators_1 == accelerators_2
    assert accelerators_1 is not accelerators_2
    assert accelerators_1.min_bounds is not accelerators_2.min_bounds
    assert accelerators_1.max_bounds is not accelerators_2.max_bounds
    assert accelerators_1.ink_min_bounds is not accelerators_2.ink_min_bounds
    assert accelerators_1.ink_max_bounds is not accelerators_2.ink_max_bounds


def test_eq() -> None:
    accelerators_1 = PcfAccelerators(
        table_format=PcfTableFormat.create(True, True, True, 2, 4),
        no_overlap=True,
        constant_metrics=True,
        terminal_font=True,
        constant_width=True,
        ink_inside=True,
        ink_metrics=True,
        draw_right_to_left=True,
        font_ascent=1,
        font_descent=2,
        max_overlap=4,
        min_bounds=PcfMetric(1, 2, 3, 4, 5, 6),
        max_bounds=PcfMetric(6, 5, 4, 3, 2, 1),
        ink_min_bounds=PcfMetric(7, 8, 9, 10, 11, 12),
        ink_max_bounds=PcfMetric(12, 11, 10, 9, 8, 7),
    )
    accelerators_2 = PcfAccelerators(
        table_format=PcfTableFormat.create(True, True, True, 2, 4),
        no_overlap=True,
        constant_metrics=True,
        terminal_font=True,
        constant_width=True,
        ink_inside=True,
        ink_metrics=True,
        draw_right_to_left=True,
        font_ascent=1,
        font_descent=2,
        max_overlap=4,
        min_bounds=PcfMetric(1, 2, 3, 4, 5, 6),
        max_bounds=PcfMetric(6, 5, 4, 3, 2, 1),
        ink_min_bounds=PcfMetric(7, 8, 9, 10, 11, 12),
        ink_max_bounds=PcfMetric(12, 11, 10, 9, 8, 7),
    )
    assert accelerators_1 == accelerators_2
