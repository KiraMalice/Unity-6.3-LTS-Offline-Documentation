---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Presets.Preset.SetDefaultPresetsForType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Presets.Preset.SetDefaultPresetsForType.html"
source_sha256: abadd2adf542672bb86e808ab8faf023eac10cabb574b4e4b7b181763e91c9f5
---

# [Preset](Presets.Preset.md).SetDefaultPresetsForType

## Declaration

```csharp
public static bool SetDefaultPresetsForType(Presets.PresetType type,
DefaultPreset[] presets);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | A valid default [PresetType](Presets.PresetType.md). |
| presets | An ordered list of [DefaultPreset](Presets.DefaultPreset.md). |

### Returns

**bool**
Returns true if the list was set as default. Returns false otherwise.

### Description

Sets a default list of Presets with a filter for a specific [PresetType](Presets.PresetType.md).

Default Presets are stored in the PresetManager. Access Presets with a script, using this method and Preset.GetDefaultListForType, or from the [Preset Manager](../Manual/class-PresetManager.md) window.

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
