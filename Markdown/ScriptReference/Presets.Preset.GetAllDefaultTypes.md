---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Presets.Preset.GetAllDefaultTypes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Presets.Preset.GetAllDefaultTypes.html"
source_sha256: b08eec3d0a0decb5174277adae2ca7f698f48b029302a9cf0cc7db947d0a532c
---

# [Preset](Presets.Preset.md).GetAllDefaultTypes

## Declaration

```csharp
public static PresetType[] GetAllDefaultTypes();
```

### Description

Returns all the [PresetType](Presets.PresetType.md) that have at least one [DefaultPreset](Presets.DefaultPreset.md) entry in the default Presets list.

Use this method to gather all existing [DefaultPreset](Presets.DefaultPreset.md) and all [Preset](Presets.Preset.md) used as default in a project.

```csharp
using UnityEditor;
using UnityEditor.Presets;
using UnityEngine;

public static class PresetExample
{
    [MenuItem("Presets Example/Log All Default Preset")]
    public static void LogDefaultPreset()
    {
        var defaultTypes = Preset.GetAllDefaultTypes();
        foreach (var defaultType in defaultTypes)
        {
            var defaults = Preset.GetDefaultPresetsForType(defaultType);
            foreach (var defaultPreset in defaults)
            {
                Debug.Log($"Default - Filter:{defaultPreset.filter}, Enabled:{defaultPreset.enabled}, Name:{defaultPreset.preset.name}", defaultPreset.preset);
            }
        }
    }
}
```
