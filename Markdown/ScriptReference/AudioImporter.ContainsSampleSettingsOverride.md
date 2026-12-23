---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioImporter.ContainsSampleSettingsOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioImporter.ContainsSampleSettingsOverride.html"
source_sha256: 70e3f7ccd3b43b7ba19cb84bc97a56b983d4a3d9c54432af1adfa0a7407166c0
---

# [AudioImporter](AudioImporter.md).ContainsSampleSettingsOverride

## Declaration

```csharp
public bool ContainsSampleSettingsOverride(BuildTargetGroup platformGroup);
```

## Declaration

```csharp
public bool ContainsSampleSettingsOverride(string platform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platformGroup | The platform for which to query if this AudioImporter has an override.  See [BuildTargetGroup](BuildTargetGroup.md) for the complete list of options. |
| platform | The platform for which to query if this AudioImporter has an override.  See [BuildTargetGroup](BuildTargetGroup.md) for the complete list of options and type the desired platform enum name in the form of a string. |

### Returns

**bool**
Returns true if the platform is currently overriden in this AudioImporter.

### Description

Returns whether the sample settings for a specified build target are currently overridden.
