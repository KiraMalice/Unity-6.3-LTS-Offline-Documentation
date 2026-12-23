---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Presets.Preset.GetDefaultPresetsForObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Presets.Preset.GetDefaultPresetsForObject.html"
source_sha256: 9c4786b0aecbc4e36ba77db07dd033e4e40c14b39c937cbc04e978921b4be15c
---

# [Preset](Presets.Preset.md).GetDefaultPresetsForObject

## Declaration

```csharp
public static Preset[] GetDefaultPresetsForObject(Object target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | The object instance tested against each DefaultPreset.m\_Filter search filter. |

### Returns

**Preset[]**
Returns an ordered list of Presets that match the specified target.

### Description

Gets the ordered list of Presets that set its default values when applied to the target.
