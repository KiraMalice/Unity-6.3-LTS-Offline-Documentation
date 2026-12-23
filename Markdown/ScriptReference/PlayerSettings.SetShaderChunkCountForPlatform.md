---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetShaderChunkCountForPlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetShaderChunkCountForPlatform.html"
source_sha256: 1738202c2f30d82a6aecaaf28f0132ed6b055b256ab87faab2e8eb49cda87b68
---

# [PlayerSettings](PlayerSettings.md).SetShaderChunkCountForPlatform

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetShaderChunkCountForPlatform(BuildTarget buildTarget,
int chunkCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The build target to set the shader chunk count for. |
| chunkCount | The maximum number of chunks to keep in memory for each shader. |

### Description

Sets the default limit on the number of shader variant chunks Unity loads and keeps in memory on the build target.

To limit the amount of memory Unity uses to [load shader variants](../Manual/shader-loading.md), you can use `SetShaderChunkCountForPlatform` to set the maximum number of compressed shader variant chunks you want Unity to load and decompress into CPU memory at one time.  
  
This parameter overrides [PlayerSettings.SetDefaultShaderChunkCount](PlayerSettings.SetDefaultShaderChunkCount.md) on the build target.  
  
The default value is `0`, which means Unity loads and decompresses all the chunks into memory.  
  
When Unity reaches the limit but needs to load another chunk, Unity removes the least recently used decompressed chunk from memory to make room.  
  
Use PlayerSettings.SetDefaultShaderChunkSizeInMBForPlatform to limit the size of compressed chunks on the build target.  
  
Additional resources: [PlayerSettings.GetShaderChunkCountForPlatform](PlayerSettings.GetShaderChunkCountForPlatform.md), [PlayerSettings.SetOverrideShaderChunkSettingsForPlatform](PlayerSettings.SetOverrideShaderChunkSettingsForPlatform.md).
