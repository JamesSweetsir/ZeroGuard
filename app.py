# ask for the original and converted files
# stop until both are uploaded
# read both, keeping every value as text
# warn and stop if headers or row counts differ
# let the user pick ID columns
# run compare_rows
# show the results in a table
# offer a download of the original data as text-preserving CSV

# show the title "ZeroGuard"
# ask for the original CSV
# if a file was uploaded:
#     show its name

from turtle import st


print("ZeroGuard")
file = input("Please upload the original CSV file: ")
if file:
    print(f"Uploaded file: {file}")
    # Here you would add code to read the CSV file and process it