import importlib.util
import os

class PluginSystem:
    def __init__(self):
        self.plugins_dir = "/home/cerberusmrxi/Desktop/Cerberus Penthouse/sdk/plugins"
        os.makedirs(self.plugins_dir, exist_ok=True)
        self.loaded_plugins = {}

    def discover_plugins(self):
        print(f"Scanning for plugins in {self.plugins_dir}...")
        for file in os.listdir(self.plugins_dir):
            if file.endswith(".py") and file != "__init__.py":
                self._load_plugin(file)

    def _load_plugin(self, filename):
        plugin_name = filename[:-3]
        path = os.path.join(self.plugins_dir, filename)
        
        spec = importlib.util.spec_from_file_location(plugin_name, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        
        if hasattr(module, 'initialize'):
            module.initialize()
            self.loaded_plugins[plugin_name] = module
            print(f"Plugin '{plugin_name}' loaded successfully.")

    def run_plugin_task(self, name, *args):
        if name in self.loaded_plugins:
            return self.loaded_plugins[name].execute(*args)
        return f"Plugin {name} not found."

if __name__ == "__main__":
    ps = PluginSystem()
    ps.discover_plugins()
