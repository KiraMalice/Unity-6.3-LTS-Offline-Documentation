---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VideoClipImporter.ClearTargetSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VideoClipImporter.ClearTargetSettings.html"
source_sha256: ec0bbc39ad7670c2675238ac9701428f6b531c091effc5bf48ef6bd4fef7db33
---

# [VideoClipImporter](VideoClipImporter.md).ClearTargetSettings

## Declaration

```csharp
public void ClearTargetSettings(string platform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platform | Platform name. |

### Description

Clears the platform-specific import settings for the specified platform and reverts them to the default settings.

Refer to [NamedBuildTarget](Build.NamedBuildTarget.md) for the complete list of options, and type the desired platform name in the form of a string. This method throws an `ArgumentException` if the string doesn't match a supported platform. Platforms without an override use [VideoClipImporter.defaultTargetSettings](VideoClipImporter-defaultTargetSettings.md).
