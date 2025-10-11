from operator import itemgetter

# Your code here
def sort_tuples_ascending(people):
    tuple_list = [tuple(i.split(',')) for i in people]
    tuples_ordenadas = sorted(tuple_list, key=itemgetter(0,1,2))
    return tuples_ordenadas


print(sort_tuples_ascending(['Tom,19,80', 'John,20,90', 'Jony,17,91', 'Jony,17,93', 'Jason,21,85']))
    