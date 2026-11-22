import math

import dearpygui.dearpygui as dpg


def create_shear_transform(angle: float) -> dpg.mvMat4:
    """Create a shear transform used in simplified spacetime diagrams."""
    slope = math.tan(angle) if angle != math.pi / 2 else 0.0
    return dpg.mvMat4(1.0, slope, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0)


def create_double_shear_transform(angle: float, scale: float = 1.0) -> dpg.mvMat4:
    """Create a symmetric double-shear transform."""
    slope = math.tan(angle) if angle != math.pi / 2 else 0.0
    return dpg.mvMat4(scale, slope, 0.0, 0.0, slope, scale, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0)


def create_hyperbolic_rotation_transform(angle: float) -> dpg.mvMat4:
    """Create a Minkowski hyperbolic rotation in the x-t plane."""
    sinh = math.sinh(angle)
    cosh = math.cosh(angle)
    return dpg.mvMat4(cosh, sinh, 0.0, 0.0, sinh, cosh, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0)


def create_rotation_transform(angle: float) -> dpg.mvMat4:
    """Create a planar rotation matrix."""
    return dpg.create_rotation_matrix(angle, [0.0, 0.0, 1.0])


def create_schwarzschild_transform(boost: float, g00: float) -> dpg.mvMat4:
    """Create a local-tetrad-to-coordinate transform for a static-observer metric.

    Composes an ordinary Minkowski hyperbolic rotation (a boost expressed in
    the observer's own local proper units) with the anisotropic scale
    ``diag(sqrt(g00), 1/sqrt(g00))`` that converts those proper units into
    coordinate units at a point where the metric's ``g_00`` coefficient is
    ``g00``. See ``spacetime_lab.schwarzschild`` for computing ``g00`` from a
    coordinate and a horizon.

    ``g00`` must be strictly positive (i.e. outside the horizon); it is not
    validated here.
    """
    scale = math.sqrt(g00)
    scale_matrix = dpg.mvMat4(
        scale, 0.0, 0.0, 0.0,
        0.0, 1.0 / scale, 0.0, 0.0,
        0.0, 0.0, 1.0, 0.0,
        0.0, 0.0, 0.0, 1.0,
    )
    return scale_matrix * create_hyperbolic_rotation_transform(boost)


def rapidity_from_angle(angle: float) -> float:
    """Return the rapidity of a worldline tilted by ``angle`` (radians) from the time axis.

    The worldline's slope is the speed ``v = tan(angle)``, and the rapidity
    is ``atanh(v)``, so ``angle`` must stay strictly between -45 and 45
    degrees (inside the light cone).
    """
    return math.atanh(math.tan(angle))
