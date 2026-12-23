---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetInvertCulling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetInvertCulling.html"
source_sha256: 2db57400dcf76711466f612bc8536fbd51a049d75020657a9712109383bbf8b6
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetInvertCulling

## Declaration

```csharp
public void SetInvertCulling(bool invertCulling);
```

### Parameters

| Parameter | Description |
| --- | --- |
| invertCulling | A boolean indicating whether to invert the backface culling (true) or not (false). |

### Description

Add a "set invert culling" command to the buffer.

When the command buffer is executed, the backface culling is either inverted (when invertCulling is set to true) or not (when invertCulling is set to false) (see [GL.invertCulling](GL-invertCulling.md)).
