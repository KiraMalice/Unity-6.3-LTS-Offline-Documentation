---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader-maximumChunksOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader-maximumChunksOverride.html"
source_sha256: 0a853186b290222029b818045b9b295d226b496b797f5a4234a7df955f4a8e60
---

# [Shader](Shader.md).maximumChunksOverride

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static int maximumChunksOverride;
```

### Description

Sets the limit on the number of shader variant chunks Unity loads and keeps in memory.

You can use `maximumChunksOverride` to limit the amount of memory Unity uses for [shader variants](../Manual/shadervariants.md).
You can use the following values:

- A positive value to set the maximum number of compressed shader variant chunks you want Unity to load and decompress into memory at one time.
- `0` to load and decompress all the chunks into memory.
- A negative value to use the value in [PlayerSettings.GetDefaultShaderChunkCount](PlayerSettings.GetDefaultShaderChunkCount.md).

The value only has an effect on shaders Unity has not yet loaded. If you change the value, Unity does not reload shaders in memory.  
  
Additional resources: [PlayerSettings.SetDefaultShaderChunkCount](PlayerSettings.SetDefaultShaderChunkCount.md).
