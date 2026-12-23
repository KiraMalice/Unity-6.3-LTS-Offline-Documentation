---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VideoClipImporter.SetTargetSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VideoClipImporter.SetTargetSettings.html"
source_sha256: 79f8ac16f43b197c132d6deba7fa198cf6465678695b00684191553945f73a3c
---

# [VideoClipImporter](VideoClipImporter.md).SetTargetSettings

## Declaration

```csharp
public void SetTargetSettings(string platform,
VideoImporterTargetSettings settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platform | Platform name. |
| settings | The new platform-specific import settings. |

### Description

Sets the platform-specific import settings for the specified platform.

Refer to [NamedBuildTarget](Build.NamedBuildTarget.md) for the complete list of options, and type the desired platform name in the form of a string. This method throws an `ArgumentException` if the string doesn't match a supported platform. Set [VideoClipImporter.defaultTargetSettings](VideoClipImporter-defaultTargetSettings.md) to change the settings that platforms without an override use.
