from manim import DOWN, ORIGIN, RIGHT, Rectangle, UL, UP, VGroup, config


def _fit_inside(mobject, box):
    if mobject.width == 0 or mobject.height == 0:
        return
    scale_factor = min(
        box.width / mobject.width,
        box.height / mobject.height,
        1.0,
    )
    mobject.scale(scale_factor)


def apply_two_column_layout(
    header,
    left_column,
    right_column,
    *,
    margin_x=0.8,
    margin_top=0.2,
    margin_bottom=0.2,
    header_height=1.6,
    header_body_gap=0.25,
    col_gap=0.9,
):
    frame_width = config.frame_width
    frame_height = config.frame_height

    safe_width = frame_width - 2 * margin_x
    safe_height = frame_height - margin_top - margin_bottom
    safe_center = ORIGIN + UP * ((margin_bottom - margin_top) / 2)
    safe_box = Rectangle(width=safe_width, height=safe_height, stroke_opacity=0)
    safe_box.move_to(safe_center)

    header_height = min(header_height, safe_height * 0.45)
    body_height = safe_height - header_height - header_body_gap
    if body_height <= 0:
        header_body_gap = 0.0
        body_height = safe_height - header_height

    header_box = Rectangle(width=safe_width, height=header_height, stroke_opacity=0)
    header_box.move_to(safe_box.get_top() + DOWN * (header_height / 2))

    body_box = Rectangle(width=safe_width, height=body_height, stroke_opacity=0)
    body_box.move_to(
        header_box.get_bottom() + DOWN * header_body_gap + DOWN * (body_height / 2)
    )

    col_width = (safe_width - col_gap) / 2
    left_box = Rectangle(width=col_width, height=body_height, stroke_opacity=0)
    right_box = Rectangle(width=col_width, height=body_height, stroke_opacity=0)

    left_box.move_to(
        body_box.get_corner(UL) + RIGHT * (col_width / 2) + DOWN * (body_height / 2)
    )
    right_box.move_to(
        body_box.get_corner(UL)
        + RIGHT * (col_width + col_gap + col_width / 2)
        + DOWN * (body_height / 2)
    )

    _fit_inside(header, header_box)
    _fit_inside(left_column, left_box)
    _fit_inside(right_column, right_box)

    header.move_to(header_box.get_corner(UL), aligned_edge=UL)
    left_column.move_to(left_box.get_corner(UL), aligned_edge=UL)
    right_column.move_to(right_box.get_corner(UL), aligned_edge=UL)

    return VGroup(header, left_column, right_column)
