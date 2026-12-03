import math
def transmogrify(things, filter_predicate, operation):

    def is_float(x):
        try:
            float(x)
            return True
        except:
            return False
    filters = {"float": is_float, 
               "odd": lambda x: is_float(x) and float(x) % 2 == 1, 
               "even": lambda x: is_float(x) and float(x) % 2 == 0,
               "integer": lambda x: is_float(x) and x % 1 == 0}
    filter_func = filters[filter_predicate]
    filtered_things = list(filter(filter_func, things))
    operations = {"sum": sum,
                  "multiply": lambda x: math.prod(x) if x else 0,
                #   "max": lambda x: sorted(x)[-1],
                  "max": max,
                  "min": min}
    func = operations[operation]
    return func(filtered_things)
