---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.ReleaseTemporaryRT.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.ReleaseTemporaryRT.html"
source_sha256: 58c66aa92591b389983bbcef83d3ef32f570606b2223da8c1917cafe00da521d
---

# [CommandBuffer](Rendering.CommandBuffer.md).ReleaseTemporaryRT

## Declaration

```csharp
public void ReleaseTemporaryRT(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | Shader property name for this texture. |

### Description

Add a "release a temporary render texture" command.

Releases a temporary render texture with given name. Presumably you have called ::GetTemporaryRT to create it before.  
  
Any temporary textures that were not explicitly released will be removed after camera is done rendering, or after [Graphics.ExecuteCommandBuffer](Graphics.ExecuteCommandBuffer.md) is done.  
  
Additional resources: [GetTemporaryRT](Rendering.CommandBuffer.GetTemporaryRT.md).
