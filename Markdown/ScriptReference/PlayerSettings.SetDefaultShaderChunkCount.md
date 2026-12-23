---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetDefaultShaderChunkCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetDefaultShaderChunkCount.html"
source_sha256: e9fcbb342b17878720bca2af971ec38cd7710c466c7e988d226c47112c3f6a57
---

# [PlayerSettings](PlayerSettings.md).SetDefaultShaderChunkCount

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetDefaultShaderChunkCount(int chunkCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The build target to set the shader chunk count for. |
| chunkCount | The maximum number of chunks to keep in memory for each shader. |

### Description

Sets the default limit on the number of shader variant chunks Unity loads and keeps in memory.

To limit the amount of memory Unity uses to [load shader variants](../Manual/shader-loading.md), you can use `SetDefaultShaderChunkCount` to set the maximum number of compressed shader variant chunks you want Unity to load and decompress into CPU memory at one time.  
  
The default value is `0`, which means Unity loads and decompresses all the chunks into memory.  
  
When Unity reaches the limit but needs to load another chunk, Unity removes the least recently used decompressed chunk from memory to make room.  
  
You can use [PlayerSettings.SetDefaultShaderChunkSizeInMB](PlayerSettings.SetDefaultShaderChunkSizeInMB.md) to limit the size of compressed chunks.  
  
Use the following to override the default shader chunk count:

- [PlayerSettings.SetShaderChunkCountForPlatform](PlayerSettings.SetShaderChunkCountForPlatform.md) to override for a build target.
- [Shader.maximumChunksOverride](Shader-maximumChunksOverride.md) to override at runtime.

Additional resources: [PlayerSettings.GetDefaultShaderChunkCount](PlayerSettings.GetDefaultShaderChunkCount.md).
