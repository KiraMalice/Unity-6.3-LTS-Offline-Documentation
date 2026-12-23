---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioImporter.ClearSampleSettingOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioImporter.ClearSampleSettingOverride.html"
source_sha256: bab662f818eb35d098536140ef7e75ac9b1404699cd12f3580d455392eefb901
---

# [AudioImporter](AudioImporter.md).ClearSampleSettingOverride

## Declaration

```csharp
public bool ClearSampleSettingOverride(BuildTargetGroup platformGroup);
```

## Declaration

```csharp
public bool ClearSampleSettingOverride(string platform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platformGroup | The platform for which to clear the overrides.  See [BuildTargetGroup](BuildTargetGroup.md) for the complete list of options. |
| platform | The platform for which to clear the overrides.  See [BuildTargetGroup](BuildTargetGroup.md) for the complete list of options and type the desired platform enum name in the form of a string. |

### Returns

**bool**
Returns true if any overrides were actually cleared.

### Description

Clears the sample settings override for the given platform.

This reverts the given platform override sample override settings, making that platform use the defaultSampleSettings..
