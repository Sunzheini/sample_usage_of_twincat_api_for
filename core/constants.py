custom_path = r'C:\Appl\Projects\C#\TcAutomation\TcAutomationLibrary\bin\Debug'    # Path to the dll folder
custom_name = 'TcAutomationLibrary'    # Name of the dll must be usable by python, not i.e. "09.Some text".

"""
Name of the namespace is "Festo.AST.Testrunner.Interfaces" and the name of the class is "Device" and it must be 
public. 'Device' is the name of the class and it is a public class. 'JsonMethodsCollection' is the name of the class, 
and it is a public static class.
"""
custom_imports = [
    {
        'TcAutomationLibrary': [
            'TcLibraryClass',
        ]
    },
]
