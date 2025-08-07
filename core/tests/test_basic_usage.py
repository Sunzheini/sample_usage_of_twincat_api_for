import unittest
from core.constants import custom_path, custom_name, custom_imports
from core.dotnet_dll_runner import DotNetDllRunner


"""
Принципа на връзка към dll е следният:
1) първо ти трябват тези трите

path: str = custom_path
name: str = custom_name
imports: list = custom_imports

2) създаваш обект
runner = DotNetDllRunner()              # 1

3) правиш следните задължителни неща с обекта и контантите от 1)
runner.register_dll(name, path)
runner.handle_imports(*imports)

4) след това пробваш да викнеш някой метод от dll-а (всички методи са посочени в `MainWindowCore.cs`). Ако извикаш 
`Start`, би трябвало `TxXaeShell` да стартира.


Сега разгледай 1 по 1 тестовете по-долу, където 1), 2), 3) и 4) са проиграни

 """


class TestBasicUsage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """Class-level setup that runs once before all tests"""
        cls.PATH = custom_path
        cls.NAME = custom_name
        cls.IMPORTS = custom_imports

    def setUp(self):
        """Instance-level setup that runs before each test"""
        self.runner = DotNetDllRunner()

    def test_created_dll_instance_is_correct(self) -> None:
        """
        Tests whether the dll runner instance is a DotNetDllRunner
        :return: None
        """
        self.assertIsInstance(self.runner, DotNetDllRunner)

    def test_dll_registration(self) -> None:
        """
        Tests whether the name and the path provided to the dll instance will be registered correctly and
        whether the imports are handled correctly
        :return: None
        """
        try:
            self.runner.register_dll(self.NAME, self.PATH)
            self.runner.handle_imports(*self.IMPORTS)
        except Exception as e:
            self.fail(f"DLL registration failed with: {str(e)}")

        self.assertEqual(self.runner.dll_folder_path, self.PATH)

    def test_instantiate_the_library_class_from_the_dll(self) -> None:
        """
        Tests whether the `TcLibraryClass` is instantiated correctly
        :return: None
        """
        self.runner.register_dll(self.NAME, self.PATH)
        self.runner.handle_imports(*self.IMPORTS)

        try:
            new_tc_library_class_instance = self.runner.TcLibraryClass()
        except Exception as e:
            self.fail(f"TcLibrary class instantiation failed with: {str(e)}")

        self.assertIsNotNone(new_tc_library_class_instance)

    def test_complete_workflow_and_calling_start_method(self) -> None:
        """
        Test the complete workflow together and then call the `Start` method from the dll
        :return: None
        """
        try:
            self.runner = DotNetDllRunner()
            self.runner.register_dll(self.NAME, self.PATH)
            self.runner.handle_imports(*self.IMPORTS)
            self.new_tc_library_class_instance = self.runner.TcLibraryClass()
        except Exception as e:
            self.fail(f"Integrated workflow failed with: {str(e)}")

        self.assertIsNotNone(self.runner)
        self.assertIsNotNone(self.new_tc_library_class_instance)

        try:
            self.new_tc_library_class_instance.Start()
        except Exception as e:
            self.fail(f"Integrated workflow failed with: {str(e)}")

    def tearDown(self) -> None:
        """Instance-level teardown that runs after each test"""
        # Clean up the runner instance
        self.runner = None
