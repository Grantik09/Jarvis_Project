import psutil


def get_system_info():

    cpu = psutil.cpu_percent()

    ram = (
        psutil.virtual_memory()
        .percent
    )

    return cpu, ram