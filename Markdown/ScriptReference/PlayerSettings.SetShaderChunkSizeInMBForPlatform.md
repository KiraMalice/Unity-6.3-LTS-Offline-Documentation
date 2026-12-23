---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetShaderChunkSizeInMBForPlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetShaderChunkSizeInMBForPlatform.html"
source_sha256: de98b3ce1c6953d8a9a16fb5db830208d630262f8a494ecaee1b0b5291ed9b6e
---

# [PlayerSettings](PlayerSettings.md).SetShaderChunkSizeInMBForPlatform

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetShaderChunkSizeInMBForPlatform(BuildTarget buildTarget,
int sizeInMegabytes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The build target to set the shader chunk size for. |
| sizeInMegabytes | The chunk size in megabytes. |

### Description

Sets the default size for compressed shader variant chunks on the build target.

Unity stores multiple [shader variants](../Manual/shadervariants.md) in compressed chunks. You can use `SetDefaultShaderChunkSizeInMBForPlatform` to set the maximum size of each chunk.  
  
This parameter overrides [PlayerSettings.SetDefaultShaderChunkSizeInMB](PlayerSettings.SetDefaultShaderChunkSizeInMB.md) on the build target.  
  
You can use this parameter with [PlayerSettings.SetShaderChunkCountForPlatform](PlayerSettings.SetShaderChunkCountForPlatform.md) to limit the amount of memory Unity uses for shader variants.  
  
Additional resources: [PlayerSettings.GetShaderChunkSizeInMBForPlatform](PlayerSettings.GetShaderChunkSizeInMBForPlatform.md).
