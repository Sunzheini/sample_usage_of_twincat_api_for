from core.constants import custom_path, custom_name, custom_imports
from core.dotnet_dll_runner import DotNetDllRunner
from core.small_gui import SmallGui


def call_the_start_method_from_the_dll() -> str:
    """
    Do the same sequence as in the test `test_complete_workflow_and_calling_start_method`
    :return: a string with the result of the operation
    """
    try:
        runner = DotNetDllRunner()
        runner.register_dll(custom_name, custom_path)
        runner.handle_imports(*custom_imports)
        new_tc_library_class_instance = runner.TcLibraryClass()
        new_tc_library_class_instance.Start()
    except Exception as e:
        return str(e)

    return "Success"


def main():
    commands = {
        'start_command': lambda: "result from command",             # първо пробвай това
        # 'start_command': call_the_start_method_from_the_dll,      # после това
    }

    gui = SmallGui(commands)
    gui.run()


if __name__ == "__main__":
    main()
