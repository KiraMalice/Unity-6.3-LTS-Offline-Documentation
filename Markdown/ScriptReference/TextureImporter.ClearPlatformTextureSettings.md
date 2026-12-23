---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter.ClearPlatformTextureSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter.ClearPlatformTextureSettings.html"
source_sha256: cbfab86a06b3f7c8f7511204b29c61077ee48b437920533486ee46b3f658c8a5
---

# [TextureImporter](TextureImporter.md).ClearPlatformTextureSettings

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public void ClearPlatformTextureSettings(string platform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platform | The platform whose settings are to be cleared (see below). |

### Description

Clears specific target platform settings.

Refer to [NamedBuildTarget](Build.NamedBuildTarget.md) for a list of valid platforms. To get the name of a platform as a string, use the `TargetName` property. For example, `UnityEditor.Build.NamedBuildTarget.Standalone.TargetName`.
