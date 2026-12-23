---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Presets.Preset.GetDefaultPresetsForType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Presets.Preset.GetDefaultPresetsForType.html"
source_sha256: 1dd89c2d9410f4e2a97b6a95355aae31f173901702f5f134c18fb12805f65b0b
---

# [Preset](Presets.Preset.md).GetDefaultPresetsForType

## Declaration

```csharp
public static DefaultPreset[] GetDefaultPresetsForType(Presets.PresetType type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | A valid default [PresetType](Presets.PresetType.md). |

### Returns

**DefaultPreset[]**
Returns a list of [DefaultPreset](Presets.DefaultPreset.md) from the PresetManager that match the specified [PresetType](Presets.PresetType.md).

### Description

Gets an ordered list of [DefaultPreset](Presets.DefaultPreset.md) based on the specified [PresetType](Presets.PresetType.md).

See also [Preset.SetDefaultPresetsForType](Presets.Preset.SetDefaultPresetsForType.md).

```csharp
using UnityEditor.Presets;
using System.Linq;

public static class PresetUility
{
    public static void InsertAsFirstDefault(Preset preset)
    {
        var type = preset.GetPresetType();
        if (type.IsValidDefault())
        {
            var list = Preset.GetDefaultPresetsForType(type).ToList();
            list.Insert(0, new DefaultPreset(string.Empty, preset));
            Preset.SetDefaultPresetsForType(type, list.ToArray());
        }
    }
}
```
