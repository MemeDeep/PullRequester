"""
version 1
all wrong
seconds = 105

seconds_to_hours = (seconds/3600)

hours_to_minutes = (seconds_to_hours/60)

seconds_to_minutes = (seconds/60)

#minutes_to_seconds = ()

print(seconds)

print(seconds_to_hours)

print(hours_to_minutes)

print(seconds_to_minutes)

"""

"""
#105 seconds -> hours : minutes : seconds     #hours 3600   minutes 60  seconds remaining
#               0    :    1    :   45          


version 2
time_given_in_seconds = 120

seconds_to_hours = (int(time_given_in_seconds/3600))

seconds_to_minutes = (int(time_given_in_seconds/60))

remaining_seconds = (time_given_in_seconds-60)

print(time_given_in_seconds, "seconds to its respective hours:minutes:seconds is ", seconds_to_hours, ":", seconds_to_minutes, ":", remaining_seconds)
"""


"""
version 3 below
assumptions: hours are infinite because we are not displaying a clock, if we were we would add a day 
counter that would count up whenver above 24 hours hit

minutes and seconds limit are 59
"""


time_given_in_seconds = 120000

seconds_to_hours = (int(time_given_in_seconds // 3600))

seconds_to_minutes = (int(time_given_in_seconds // 60))

remaining_minutes = seconds_to_minutes % 60

remaining_seconds = (time_given_in_seconds % 60)

print(time_given_in_seconds, "seconds to its respective hours:minutes:seconds is ", seconds_to_hours, ":", remaining_minutes, ":", remaining_seconds)