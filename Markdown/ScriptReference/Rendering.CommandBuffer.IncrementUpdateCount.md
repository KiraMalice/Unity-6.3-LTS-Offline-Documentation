---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.IncrementUpdateCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.IncrementUpdateCount.html"
source_sha256: 206ea25e4e6a784d411d53480dafc1e6854482e25d87e78f8555345d46115b4b
---

# [CommandBuffer](Rendering.CommandBuffer.md).IncrementUpdateCount

## Declaration

```csharp
public void IncrementUpdateCount(Rendering.RenderTargetIdentifier dest);
```

### Parameters

| Parameter | Description |
| --- | --- |
| dest | Increments the updateCount for this Texture. |

### Description

Increments the updateCount property of a Texture.

This is useful if the execution of a command buffer mutates a Texture because you can rely on the Texture's updateCount to detect any changes.
