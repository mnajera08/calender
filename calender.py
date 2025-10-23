"Monday": ["Computer Science Class", "Workout", "Walk the dog"],
    "Tuesday": ["Work", "Math Class", "Watch my friend's kid"],
    "Wednesday": ["Computer Science Class", "Workout", "Walk the dog"],
    "Thursday": ["Reading", "Workout", "Free Day"],
    "Friday": ["Homework", "Workout", "Go out with friends"],
    "Saturday": ["Off"],
    "Sunday": ["Off"]
}

YEAR = 2025
MONTH = 10
DAYS_IN_MONTH = 31

DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

def generate_monthly_schedule(year, month, days_in_month, schedule):
    print(f"\n--- MONTHLY SCHEDULE: {calendar.month_name[month]} {year} ---\n")
    
    current_date = date(year, month, 1)
    
    for day_num in range(1, days_in_month + 1):
        day_index = current_date.weekday()
        day_name = DAY_NAMES[day_index]
        
        activities = schedule.get(day_name, ["No defined activities"])
        activity_list = ", ".join(activities)
        
        print(f"Day {day_num:2} ({day_name:9}): {activity_list}")
        
        current_date += timedelta(days=1)

generate_monthly_schedule(YEAR, MONTH, DAYS_IN_MONTH, weekly_schedule)