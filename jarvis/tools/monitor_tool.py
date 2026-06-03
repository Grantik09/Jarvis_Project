import psutil


def get_cpu_usage():

    return psutil.cpu_percent()


def get_ram_usage():

    return psutil.virtual_memory().percent