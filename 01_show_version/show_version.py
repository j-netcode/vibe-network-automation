
from nornir import InitNornir
from nornir_scrapli.tasks import send_command
from nornir_utils.plugins.functions import print_result

nr = InitNornir(config_file="config.yaml")

def show_version_task(task):
    try:
        result = task.run(task=send_command, command="show version")
    except Exception as e:
        print(f"An error occurred on {task.host}: {e}")
        return None
    return result

results = nr.run(task=show_version_task)
print_result(results)
