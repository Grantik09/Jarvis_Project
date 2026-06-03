execution_history = []


def add_execution(step, result):

    execution_history.append({

        "step": step,
        "result": result
    })


def get_execution_history():

    return execution_history