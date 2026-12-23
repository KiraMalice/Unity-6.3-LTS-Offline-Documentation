---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.CopyBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.CopyBuffer.html"
source_sha256: 5b39bb52df4ae396ebef247b500ee7dd4d4fccf5855b0812e6175dbcbb1b02ec
---

# [CommandBuffer](Rendering.CommandBuffer.md).CopyBuffer

## Declaration

```csharp
public void CopyBuffer(GraphicsBuffer source,
GraphicsBuffer dest);
```

### Parameters

| Parameter | Description |
| --- | --- |
| source | The source buffer. |
| dest | The destination buffer. |

### Description

Adds a command to copy the contents of one [GraphicsBuffer](GraphicsBuffer.md) into another.

This is the equivalent of calling [Graphics.CopyBuffer](Graphics.CopyBuffer.md), using a CommandBuffer.
