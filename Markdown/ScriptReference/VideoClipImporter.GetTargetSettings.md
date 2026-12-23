---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VideoClipImporter.GetTargetSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VideoClipImporter.GetTargetSettings.html"
source_sha256: 554580bb72a8ee5553f262d67ef3c99db407dbd078b72916e8b352f9d900dd9a
---

# [VideoClipImporter](VideoClipImporter.md).GetTargetSettings

## Declaration

```csharp
public VideoImporterTargetSettings GetTargetSettings(string platform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platform | Platform name. |

### Returns

**VideoImporterTargetSettings**
The platform-specific import settings for the specified platform.

### Description

Returns the platform-specific import settings for the specified platform.

Refer to [NamedBuildTarget](Build.NamedBuildTarget.md) for the complete list of options, and type the desired platform name in the form of a string. This method throws an `ArgumentException` if the string doesn't match a supported platform. To get the settings that platforms without an override use, refer to [VideoClipImporter.defaultTargetSettings](VideoClipImporter-defaultTargetSettings.md).
