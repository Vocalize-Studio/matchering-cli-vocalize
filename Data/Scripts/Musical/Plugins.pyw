import os
import sys
from pathlib import Path

try:
    from pedalboard import load_plugin, VST3Plugin, AudioUnitPlugin
    PEDALBOARD_AVAILABLE = True
except ImportError:
    PEDALBOARD_AVAILABLE = False
    load_plugin = None
    VST3Plugin = None
    AudioUnitPlugin = None

def get_common_plugin_paths():
    system = sys.platform
    paths = []
    
    if system == "darwin":  # macOS
        paths.extend([
            "/Library/Audio/Plug-Ins/VST3",
            "/Library/Audio/Plug-Ins/Components",
            "~/Library/Audio/Plug-Ins/VST3",
            "~/Library/Audio/Plug-Ins/Components"
        ])
    elif system == "win32":  # Windows
        paths.extend([
            "C:\\Program Files\\Common Files\\VST3",
            "C:\\Program Files (x86)\\Common Files\\VST3",
            "C:\\Program Files\\Steinberg\\VstPlugins",
            "C:\\Program Files (x86)\\Steinberg\\VstPlugins"
        ])
    else:  # Linux
        paths.extend([
            "~/.vst3",
            "/usr/lib/vst3",
            "/usr/local/lib/vst3",
            "~/.lv2",
            "/usr/lib/lv2",
            "/usr/local/lib/lv2"
        ])
    
    return [Path(p).expanduser() for p in paths]

def find_plugins():
    if not PEDALBOARD_AVAILABLE:
        return {}
    
    plugins = {
        "eq": [],
        "compressor": [],
        "limiter": [],
        "stereo": []
    }
    
    search_paths = get_common_plugin_paths()
    
    for path in search_paths:
        if path.exists():
            for plugin_path in path.rglob("*"):
                if plugin_path.is_file() and plugin_path.suffix.lower() in ['.vst3', '.component']:
                    try:
                        plugin_name = plugin_path.stem.lower()
                        
                        # Categorize plugins by name patterns
                        if any(keyword in plugin_name for keyword in ['eq', 'equalizer', 'filter', 'nova']):
                            plugins["eq"].append(str(plugin_path))
                        elif any(keyword in plugin_name for keyword in ['comp', 'compressor', 'kotelnikov']):
                            plugins["compressor"].append(str(plugin_path))
                        elif any(keyword in plugin_name for keyword in ['limit', 'limiter', 'brick']):
                            plugins["limiter"].append(str(plugin_path))
                        elif any(keyword in plugin_name for keyword in ['stereo', 'width', 'imager']):
                            plugins["stereo"].append(str(plugin_path))
                            
                    except Exception:
                        continue
    
    return plugins

def load_plugin_safe(plugin_path):
    if not PEDALBOARD_AVAILABLE:
        return None
        
    try:
        return load_plugin(plugin_path)
    except Exception as e:
        logger.warning(f"Failed to load plugin {plugin_path}: {e}")
        return None

def get_recommended_free_plugins():
    return {
        "eq": [
            "TDR Nova (Tokyo Dawn Records)",
            "ReaEQ (Cockos)",
            "MEqualizer (MeldaProduction)"
        ],
        "compressor": [
            "TDR Kotelnikov (Tokyo Dawn Records)",
            "OTT (Xfer Records)",
            "Rough Rider 3 (Audio Damage)"
        ],
        "limiter": [
            "TDR Limiter 6 GE (Tokyo Dawn Records)",
            "LoudMax (Thomas Mundt)",
            "Invisible Limiter (Ardour)"
        ],
        "stereo": [
            "A1StereoControl (Alex Hilton)",
            "MStereoProcessor (MeldaProduction)",
            "Voxengo MSED"
        ]
    }

class PluginManager:
    def __init__(self):
        self.available_plugins = find_plugins() if PEDALBOARD_AVAILABLE else {}
        self.loaded_plugins = {}
    
    def get_best_plugin(self, category):
        if not PEDALBOARD_AVAILABLE:
            return None
            
        if category not in self.available_plugins:
            return None
            
        plugins_list = self.available_plugins[category]
        if not plugins_list:
            return None
            
        # Try to load the first available plugin
        for plugin_path in plugins_list:
            plugin = load_plugin_safe(plugin_path)
            if plugin:
                return plugin
                
        return None
    
    def has_plugins(self):
        return PEDALBOARD_AVAILABLE and any(self.available_plugins.values())
    
    def get_plugin_count(self):
        if not PEDALBOARD_AVAILABLE:
            return 0
        return sum(len(plugins) for plugins in self.available_plugins.values())

# Global plugin manager instance
plugin_manager = PluginManager()