---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Presets.Preset.UpdateProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Presets.Preset.UpdateProperties.html"
source_sha256: 6498b56d937f99c0f2e29d1c3958718f9010e7bdb9c4265d10131e40a41f9c95
---

# [Preset](Presets.Preset.md).UpdateProperties

## Declaration

```csharp
public bool UpdateProperties(Object source);
```

### Parameters

| Parameter | Description |
| --- | --- |
| source | Used by the Preset to get its new serialized values. |

### Returns

**bool**
Returns true if the Preset was updated, false otherwise.

### Description

Updates this Preset's properties from the given Object's values. The given Object's type must match this Preset's type.
