---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Presets.Preset.ApplyTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Presets.Preset.ApplyTo.html"
source_sha256: ae5bb5b09c1ff0078c4e4e3b11a60869a55d0dd0314c7fdef0bcfda248cfb24f
---

# [Preset](Presets.Preset.md).ApplyTo

## Declaration

```csharp
public bool ApplyTo(Object target);
```

## Declaration

```csharp
public bool ApplyTo(Object target,
string[] selectedPropertyPaths);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | The target object that will be updated with the Preset serialized values. |
| selectedPropertyPaths | Optional list of property names that are applied to the target. |

### Returns

**bool**
Returns true if the target object was successfully updated by the Preset, false otherwise.

### Description

Applies this Preset to the target object.
