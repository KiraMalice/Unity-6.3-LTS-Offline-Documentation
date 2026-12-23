---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetShaderChunkSizeInMBForPlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetShaderChunkSizeInMBForPlatform.html"
source_sha256: 6004a99342bbd3ce9941c5feaf849285770df9cde60e2625e16322636ad7a800
---

# [PlayerSettings](PlayerSettings.md).GetShaderChunkSizeInMBForPlatform

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static int GetShaderChunkSizeInMBForPlatform(BuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The build target to get the shader chunk size for. |

### Description

Gets the default size for compressed shader variant chunks for the build target.

Additional resources: [PlayerSettings.SetDefaultShaderChunkSizeInMB](PlayerSettings.SetDefaultShaderChunkSizeInMB.md), [PlayerSettings.SetShaderChunkSizeInMBForPlatform](PlayerSettings.SetShaderChunkSizeInMBForPlatform.md).
