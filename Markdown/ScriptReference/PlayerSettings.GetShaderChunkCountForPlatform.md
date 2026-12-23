---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetShaderChunkCountForPlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetShaderChunkCountForPlatform.html"
source_sha256: 83743a0fce2514ba1c555530dd737b7ed37fd6eeb2e4b83542d91ada17e60405
---

# [PlayerSettings](PlayerSettings.md).GetShaderChunkCountForPlatform

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static int GetShaderChunkCountForPlatform(BuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The build target to get the shader chunk count for. |

### Description

Gets the default limit on the number of shader variant chunks Unity loads and keeps in memory for the build target.

Additional resources: [PlayerSettings.SetShaderChunkCountForPlatform](PlayerSettings.SetShaderChunkCountForPlatform.md).
