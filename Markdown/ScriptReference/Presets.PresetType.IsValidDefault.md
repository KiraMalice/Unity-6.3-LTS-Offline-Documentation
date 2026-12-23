---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Presets.PresetType.IsValidDefault.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Presets.PresetType.IsValidDefault.html"
source_sha256: 7bdd1f9300d5fc0144f76f3ca447bc8b24b78201b3f6b3f94228941f1145e8bd
---

# [PresetType](Presets.PresetType.md).IsValidDefault

## Declaration

```csharp
public bool IsValidDefault();
```

### Returns

**bool**
Returns true if the [PresetType](Presets.PresetType.md) is a valid default type. Returns false otherwise.

### Description

Checks whether a [PresetType](Presets.PresetType.md) can be used within the [DefaultPreset](Presets.DefaultPreset.md) system.

Supported default types are Component and AssetImporter derived classes.
See also [Preset Manager](../Manual/class-PresetManager.md).
