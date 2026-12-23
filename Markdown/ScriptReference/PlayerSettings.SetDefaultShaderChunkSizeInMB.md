---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetDefaultShaderChunkSizeInMB.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetDefaultShaderChunkSizeInMB.html"
source_sha256: 9a5464c1656ae3b32aae754ff928101161ac784283b37a23792ba885d7fdec70
---

# [PlayerSettings](PlayerSettings.md).SetDefaultShaderChunkSizeInMB

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetDefaultShaderChunkSizeInMB(int sizeInMegabytes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sizeInMegabytes | The chunk size in megabytes. |

### Description

Sets the default size for compressed shader variant chunks.

Unity stores multiple [shader variants](../Manual/shadervariants.md) in compressed chunks. You can use `SetDefaultShaderChunkSizeInMB` to set the maximum size of each chunk.  
  
You can use this parameter with [PlayerSettings.SetDefaultShaderChunkCount](PlayerSettings.SetDefaultShaderChunkCount.md) to limit the amount of memory Unity uses for shader variants.  
  
Use [PlayerSettings.SetShaderChunkSizeInMBForPlatform](PlayerSettings.SetShaderChunkSizeInMBForPlatform.md) to override the default shader chunk size for a build target.  
  
Additional resources: [PlayerSettings.GetDefaultShaderChunkSizeInMB](PlayerSettings.GetDefaultShaderChunkSizeInMB.md).
