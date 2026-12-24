# lost_leading_zeros(original, converted):
#     yes if original starts with "0"
#         and converted is shorter
#         and both match once left zeros are removed

# changed_long_number(original, converted):
#     yes if original is all digits
#         and longer than 15
#         and the two differ

# became_date(original, converted):
#     yes if the two differ
#         and converted looks like a date (day-month, month-day, etc.)

# check_value(original, converted):
#     run all three checks
#     return the names of any that say yes

# compare_rows(original_rows, converted_rows, id_columns):
#     start an empty list of problems
#     for each pair of rows, keeping the row number:
#         for each chosen column:
#             run check_value
#             if anything was found:
#                 save row number, column, both values, problems
#     return the list