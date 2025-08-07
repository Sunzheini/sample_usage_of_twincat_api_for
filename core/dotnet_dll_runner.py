import clr
import sys
import os


class DotNetDllRunner:
    """
    This class is used to register dlls and import classes from the corresponding namespaces.
    You can then use the classes as attributes of the DllRunner object.
    """
    def __init__(self):
        self.dll_folder_path = None

    def register_dll(self, dll_name, dll_folder_path=None):
        """
        Register the dll name and adds the path to the dll folder to the sys.path

        sys.path is a list that contains strings representing directories
        where Python looks for modules to import. When Python encounters an
        import statement, it searches through the directories listed in sys.path
        to find the specified module.

        :param dll_name: name of the dll must be usable by python, not i.e. "09.Some text", but
        "Festo.AST.Testrunner.Interfaces.NFCL" or "System.Windows.Forms"
        :param dll_folder_path: path to the dll folder, where the dll is located
        """
        if dll_folder_path is not None:
            self.dll_folder_path = dll_folder_path
            dll_path = os.path.abspath(self.dll_folder_path)

            # Check if the DLL path is already in sys.path
            if dll_path not in sys.path:
                sys.path.append(dll_path)

        clr.AddReference(dll_name)

    def handle_imports(self, *args):
        """
        Imports classes from the corresponding namespaces
        :param args: it is a list of dictionaries, where the key is the namespace and the value is a
        list of classes
        The name of the namespace must be something like "Festo.AST.Testrunner.Interfaces".
        The name of the class must be something like "Device" and it must be public. Can also be a
        static class.
        """
        # Internal method to import namespaces and classes
        for arg in args:
            for namespace, classes in arg.items():
                try:
                    exec(f"import {namespace}")
                except ImportError as e:
                    print(f"Failed to import namespace {namespace}: {e}")
                    continue

                for class_name in classes:
                    try:
                        exec(f"from {namespace} import {class_name}")
                        setattr(self, class_name, eval(class_name))
                    except ImportError as e:
                        print(f"Failed to import class {class_name} from namespace {namespace}: {e}")
                    except Exception as e:
                        print(f"Error occurred while importing class {class_name} from namespace "
                              f"{namespace}: {e}")

    @staticmethod
    def translate_python_list_to_dotnet_generic_list(python_list, type_of_list):
        """
        Translates a Python list to a .NET List<T>
        Example:
        dotnet_device_list = runner.translate_python_list_to_dotnet_generic_list(
                [runner.Device('id1', '1', '1'), runner.Device('id2', '2', '2')],
                runner.Device
            )
        :param type_of_list: the type of the list, i.e. list of objects of type Device
        :param python_list: Python list
        :return: .NET List<T>
        """
        if not isinstance(python_list, list):
            raise ValueError("The first argument must be a list")

        dotnet_list = clr.System.Collections.Generic.List[type_of_list]()
        [dotnet_list.Add(item) for item in python_list]
        return dotnet_list
