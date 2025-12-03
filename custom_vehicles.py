'''
This module creates overrides of the base IDMVehicle
class with specific behavior profiles emulating various
different cooperation levels
'''

from highway_env.vehicle.controller import ControlledVehicle
from highway_env.vehicle.behavior import IDMVehicle

class Custom025CoopIDMVehicle(IDMVehicle):
    #def __init__(self):
    
    # Longitudinal policy parameters
    ## Maximum acceleration
    ACC_MAX = 6.0  # [m/s2]
    ## Desired maximum acceleration
    COMFORT_ACC_MAX = 3.0  # [m/s2]
    ## Desired maximum deceleration.
    COMFORT_ACC_MIN = -5.0  # [m/s2]
    ## Desired jam distance to the front vehicle
    DISTANCE_WANTED = 5.0 + ControlledVehicle.LENGTH  # [m]
    ## Desired time gap to the front vehicle
    TIME_WANTED = 1.5  # [s]
    ## Exponent of the velocity term
    DELTA = 4.0  # []
    ## Range of delta when chosen randomly
    DELTA_RANGE = [3.5, 4.5]

    # Lateral policy parameters
    POLITENESS = 0.0  # in [0, 1]
    LANE_CHANGE_MIN_ACC_GAIN = 0.2  # [m/s2]
    LANE_CHANGE_MAX_BRAKING_IMPOSED = 2.0  # [m/s2]
    LANE_CHANGE_DELAY = 1.0  # [s]


class CustomCoop1IDMVehicle(IDMVehicle):
    # Longitudinal policy parameters
    ACC_MAX = 6.0  # [m/s2]
    COMFORT_ACC_MAX = 3.0  # [m/s2]
    COMFORT_ACC_MIN = -5.0  # [m/s2]
    DISTANCE_WANTED = 15.0 + ControlledVehicle.LENGTH  # [m]
    TIME_WANTED = 5  # [s]
    DELTA = 4.0  # []

    # Lateral & Cooperative merge parameters
    POLITENESS = 0.9  # in [0, 1]
    LANE_CHANGE_MIN_ACC_GAIN = 1.20  # from merge_acc_gain
    LANE_CHANGE_MAX_BRAKING_IMPOSED = 2.0  # [m/s2]
    LANE_CHANGE_DELAY = 1.0  # [s]
    MERGE_VEL_RATIO = 0.75
    MERGE_TARGET_VEL = 30.0
    TARGET_VELOCITY = 28.0


class CustomCoop2IDMVehicle(IDMVehicle):
    # Longitudinal policy parameters
    ACC_MAX = 7.0  # [m/s2]
    COMFORT_ACC_MAX = 4.0  # [m/s2]
    COMFORT_ACC_MIN = -4.0  # [m/s2]
    DISTANCE_WANTED = 10.0 + ControlledVehicle.LENGTH  # [m]
    TIME_WANTED = 4.0  # [s]
    DELTA = 4.0  # []

    # Lateral & Cooperative merge parameters
    POLITENESS = 0.7  # in [0, 1]
    LANE_CHANGE_MIN_ACC_GAIN = 1.05  # from merge_acc_gain
    LANE_CHANGE_MAX_BRAKING_IMPOSED = 2.0  # [m/s2]
    LANE_CHANGE_DELAY = 1.0  # [s]
    MERGE_VEL_RATIO = 0.75
    MERGE_TARGET_VEL = 30.0
    TARGET_VELOCITY = 30.0


class CustomCoop3IDMVehicle(IDMVehicle):
    # Longitudinal policy parameters
    ACC_MAX = 8.0  # [m/s2]
    COMFORT_ACC_MAX = 5.0  # [m/s2]
    COMFORT_ACC_MIN = -3.0  # [m/s2]
    DISTANCE_WANTED = 5.0 + ControlledVehicle.LENGTH  # [m]
    TIME_WANTED = 1.2  # [s]
    DELTA = 4.0  # []
    DELTA_RANGE = [3.5, 4.5]

    # Lateral & Cooperative merge parameters
    POLITENESS = 0.5  # in [0, 1]
    LANE_CHANGE_MIN_ACC_GAIN = 0.90  # from merge_acc_gain
    LANE_CHANGE_MAX_BRAKING_IMPOSED = 2.0  # [m/s2]
    LANE_CHANGE_DELAY = 1.0  # [s]
    MERGE_VEL_RATIO = 0.75
    MERGE_TARGET_VEL = 30.0
    TARGET_VELOCITY = 31.0


class CustomCoop4IDMVehicle(IDMVehicle):
    # Longitudinal policy parameters
    ACC_MAX = 9.0  # [m/s2]
    COMFORT_ACC_MAX = 6.0  # [m/s2]
    COMFORT_ACC_MIN = -2.0  # [m/s2]
    DISTANCE_WANTED = 5.0 + ControlledVehicle.LENGTH  # [m]
    TIME_WANTED = 1.0  # [s]
    DELTA = 4.0  # []
    DELTA_RANGE = [3.5, 4.5]

    # Lateral & Cooperative merge parameters
    POLITENESS = 0.3  # in [0, 1]
    LANE_CHANGE_MIN_ACC_GAIN = 0.80  # from merge_acc_gain
    LANE_CHANGE_MAX_BRAKING_IMPOSED = 2.0  # [m/s2]
    LANE_CHANGE_DELAY = 1.0  # [s]
    MERGE_VEL_RATIO = 0.75
    MERGE_TARGET_VEL = 30.0
    TARGET_VELOCITY = 32.0


class CustomCoop5IDMVehicle(IDMVehicle):
    # Longitudinal policy parameters
    ACC_MAX = 10.0  # [m/s2]
    COMFORT_ACC_MAX = 7.0  # [m/s2]
    COMFORT_ACC_MIN = -1.0  # [m/s2]
    DISTANCE_WANTED = 5.0 + ControlledVehicle.LENGTH  # [m]
    TIME_WANTED = 0.8  # [s]
    DELTA = 4.0  # []
    DELTA_RANGE = [3.5, 4.5]

    # Lateral & Cooperative merge parameters
    POLITENESS = 0.1  # in [0, 1]
    LANE_CHANGE_MIN_ACC_GAIN = 0.60  # from merge_acc_gain
    LANE_CHANGE_MAX_BRAKING_IMPOSED = 2.0  # [m/s2]
    LANE_CHANGE_DELAY = 1.0  # [s]
    MERGE_VEL_RATIO = 0.75
    MERGE_TARGET_VEL = 30.0
    TARGET_VELOCITY = 33.0
