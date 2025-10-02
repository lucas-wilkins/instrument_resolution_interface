import numpy as np
from abc import ABC, abstractmethod
from numpy.typing import ArrayLike

# Two types that will describe the QE format and data format, for now, just numpy arrays
QEType = np.ndarray
DataType = np.ndarray
# Data type for describing ellipsoids, again, just an array for now
EllipsoidData = np.ndarray

class ResolutionModel(ABC):
    """ Base class, minimal set of things that anything using it will need to have, no details about
    what it is """

    @abstractmethod
    def apply(self, input_qe_points: QEType, data: DataType, output_qe_points) -> DataType:
        """ Apply this resolution model to data"""

    @abstractmethod
    def required_points(self, qe_points: QEType) -> QEType:
        """ What q/E points do we need to sample to be able to apply the resolution model to the data """

    @abstractmethod
    def ellipsoids(self, qe_points: QEType) -> EllipsoidData:
        """ Resolution ellipsoids for given q/E points """

    @abstractmethod
    def noise_model(self, qe_points: QEType, data: DataType):
        """ Maybe we want to include models of noise too?? """

#
# Implement some common patterns for defining resolution functions
#

class GaussianResolutionModel(ResolutionModel):
    """ Schematic example of a sublass that we would probably want to include, basic gaussian model"""

    # Implementation of ellipsoid function still abstract


    @staticmethod
    def apply_ellipsoids(input_qe_points: QEType, data: DataType, output_qe_points, ellipsoids: EllipsoidData):
        """ Apply resolution function"""

    def apply(self, input_qe_points: QEType, data: DataType, output_qe_points) -> DataType:

        # Get ellipsoids for points
        ellipsoids = self.ellipsoids(input_qe_points)

        return GaussianResolutionModel.apply_ellipsoids(input_qe_points, data, output_qe_points, ellipsoids)


class InterpolatedResolutionModel(ResolutionModel):
    """ Anothing common method, resolution functions defined on a grid, interpolated in between """
    def __init__(self, ellipse_data: EllipsoidData):
        self.ellipsoids = ellipse_data

    def apply(self, input_qe_points: QEType, data: DataType, output_qe_points) -> DataType:
        """ Do interpolation stuff """

