import time
import pandas as pd 
import numpy as np 

CITY_DATA = { 'chicago': 'chicago.csv',
              'new york city': 'new_york_city.csv',
              'washington': 'washington.csv' }
WEEK_DAYS = {
    'saturday' : 6 ,
    'sunday' : 0 ,
    'monday' : 1,
    'teusday': 2,
    'wendesday' : 3,
    'thursday' : 4,
    'friday' : 5
}

def get_filters():
    """
    Asks user to specify a city, month, and day to analyze.

    Returns:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    """
    print('Hello! Let\'s explore some US bikeshare data!')
    # TO DO: get user input for city (chicago, new york city, washington). HINT: Use a while loop to handle invalid inputs
    print('-'*40)
    while True:
        try:
            city = str(input("inter the name of the city you want to look for in this list [chicago , new_york_city , washington] "))
            break
        except:
            print(e+"enter only strings")
    print('-'*40)

    # TO DO: get user input for month (all, january, february, ... , june)
    month = int(input("inter the month you are intrested in in number "))
    print('-'*40)

    # TO DO: get user input for day of week (all, monday, tuesday, ... sunday)
    day = int(input("""enter the number of the day such as the following dict:
    sunday      0
    monday      1
    teusday     2
    wendesday   3
    thursday    4
    friday      5
    saturday    6 \n                 """))
    print('-'*40)

    return city, month, day


def load_data(city, month, day):
    """
    Loads data for the specified city and filters by month and day if applicable.

    Args:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    Returns:
        df - Pandas DataFrame containing city data filtered by month and day
    """

    CITY_DATA = { 'chicago': 'chicago.csv',
              'new york city': 'new_york_city.csv',
              'washington': 'washington.csv' }
    
    print(city)
    print(CITY_DATA[city])
    # read the city file 
    df = pd.read_csv(CITY_DATA[city])
    
    # convert the Start Time column to datetime
    df['Start Time'] = pd.to_datetime(df['Start Time'])

    # extract month and day of week from Start Time to create new columns
    df['month'] = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.weekday
    df['hour'] = df['Start Time'].dt.hour

    # filter the rows woth month then with day
    df2 = df[df["month"] == month]
    df2 = df[df["day_of_week"] == day]

    return df2


def time_stats(df):
    """Displays statistics on the most frequent times of travel."""

    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

    # TO DO: display the most common month
    val = df['month'].value_counts().max()
    val2 = df["month"].max()

    print(f"the most common month is {val2} with {val} time repeated" )

    # TO DO: display the most common day of week
    day = df['day_of_week'].value_counts().max()
    day2 = df["day_of_week"].max()
    print(f"the most common day is {day2} with {day} time repeated" )


    # TO DO: display the most common start hour
    hour = df['hour'].value_counts().max()
    hour2 = df["hour"].max()
    print(f"the most common hour is {hour2} with {hour} time repeated" )


    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def station_stats(df):
    """Displays statistics on the most popular stations and trip."""

    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    # TO DO: display most commonly used start station
    station = df["Start Station"].max()
    print(f"the most common station is {station}" )


    # TO DO: display most commonly used end station
    end_station = df["End Station"].max()
    print(f"the most common station is {end_station}" )

    # TO DO: display most frequent combination of start station and end station trip
    df["station_combinations"] = df["Start Station"]+df["End Station"] 
    mfsc =  df["station_combinations"].value_counts().max()
    print(f"the most common stations combinations is {mfsc}" )


    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""

    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    # TO DO: display total travel time


    # TO DO: display mean travel time


    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def user_stats(df):
    """Displays statistics on bikeshare users."""

    print('\nCalculating User Stats...\n')
    start_time = time.time()

    # TO DO: Display counts of user types


    # TO DO: Display counts of gender


    # TO DO: Display earliest, most recent, and most common year of birth


    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        user_stats(df)

        restart = input('\nWould you like to restart? Enter yes or no.\n')
        if restart.lower() != 'yes':
            break


if __name__ == "__main__":
	main()
