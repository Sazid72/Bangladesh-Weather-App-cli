from weather_report_function import weather_report

def main():
    while True:
        city = input("Enter your city: ").title()

        if weather_report(city):
            break
        
if __name__ == '__main__':
    main()
    