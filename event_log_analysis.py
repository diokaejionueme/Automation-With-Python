# -*- coding: utf-8 -*-


# This function takes an event object and returns its date
def get_event_date(event):
  return event.date

# This function takes a list of event objects, sorts them by date,
# and then processes each event to track current users on each machine.
# It returns a dictionary where keys are machine names and values are sets of logged-in users.
def current_users(events):
  events.sort(key=get_event_date) # Sort events by date
  machines = {} # Initialize a dictionary to store machines and logged-in users
  for event in events: # Iterate through each event
    if event.machine not in machines:
      machines[event.machine] = set() # Add machine to dictionary if not present
    if event.type == "login":
      machines[event.machine].add(event.user) # Add user to the set of logged-in users for the machine on login
    elif event.type == "logout":
      if event.user in machines[event.machine]:
        machines[event.machine].remove(event.user) # Remove user from the set of logged-in users for the machine on logout
  return machines # Return the dictionary of machines and users

# This function takes the machines dictionary and generates a report
# printing the machine name and the list of logged-in users for machines with active users.
def generate_report(machines):
    for machine, users in machines.items(): # Iterate through machines and their users
      if len(users) > 0: # Check if there are any logged-in users for the machine
        user_list = ", ".join(users) # Join the set of users into a comma-separated string
        print("{}: {}".format(machine, user_list)) # Print the machine name and the list of users

# This class represents an event with date, type (login/logout), machine name, and user.
class Event:
  def __init__(self, event_date, event_type, machine_name, user):
    self.date = event_date
    self.type = event_type
    self.machine = machine_name
    self.user = user


# Create a list of Event objects representing various login and logout events.
events = [
  Event('2020-01-21 12:45:46', 'login', 'myworkstation.local', 'jordan'),
  Event('2020-01-22 15:53:42', 'logout', 'webserver.local', 'jordan'),
  Event('2020-01-21 18:53:21', 'login', 'webserver.local', 'lane'),
  Event('2020-01-22 10:25:34', 'logout', 'myworkstation.local', 'jordan'),
  Event('2020-01-21 08:20:01', 'login', 'webserver.local', 'jordan'),
  Event('2020-01-23 11:24:35', 'login', 'mailserver.local', 'chris'),
]

# Call the current_users function to get the dictionary of current users on each machine.
users = current_users(events)
# Print the dictionary of current users.
print(users)

# Call the generate_report function to print a report of machines with active users.
generate_report(users)

