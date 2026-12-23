---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Presets.PresetType.IsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Presets.PresetType.IsValid.html"
source_sha256: 594deb6785ed5aa862b84b5f357868c1cace6bea7f51aeea2e504817bc0a9c7d
---

# [PresetType](Presets.PresetType.md).IsValid

## Declaration

```csharp
public bool IsValid();
```

### Returns

**bool**
Returns true if the [PresetType](Presets.PresetType.md) is valid. Returns false otherwise.

### Description

Checks whether a [PresetType](Presets.PresetType.md) corresponds with a valid native or managed class.

A PresetType is invalid when a MonoScript has been removed from the project, or the file containing a MonoBehaviour has been renamed and no longer matches the class name, or the type is explicitely excluded using [ExcludeFromPresetAttribute](ExcludeFromPresetAttribute.md).
