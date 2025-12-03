# from typing import Callable

# def linear_schedule(progress_remaining: float, initial_value: float) -> Callable[[float], float]:
#     """
#     Linear learning rate schedule.

#     :param initial_value: Initial learning rate.
#     :return: schedule that computes
#       current learning rate depending on remaining progress
#     """
#     def func(progress_remaining: float) -> float:
#         """
#         Progress will decrease from 1 (beginning) to 0.

#         :param progress_remaining:
#         :return: current learning rate
#         """
#         return progress_remaining * initial_value

#     return func

class LinearSchedule:
    def __init__(self, initial_value: float):
        self.initial_value = initial_value

    def __call__(self, progress_remaining: float) -> float:
        """
        Progress decreases from 1 (start) to 0 (end).
        """
        return progress_remaining * self.initial_value