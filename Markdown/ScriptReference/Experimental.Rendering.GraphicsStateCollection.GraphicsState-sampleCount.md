---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.GraphicsState-sampleCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.GraphicsState-sampleCount.html"
source_sha256: 78c51d85a32a1b4e2a45ae35a65c79e5c18e1947b87d8fa694b0194e5357fc6b
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection.GraphicsState](Experimental.Rendering.GraphicsStateCollection.GraphicsState.md).sampleCount

## Declaration

```csharp
public int sampleCount;
```

### Description

The number of samples per pixel in this rendering configuration.

Must always be 1 or more. A value greater than 1 indicates the rendering configuration is using multi-sampled anti-aliasing.
See: [CommandBuffer.BeginRenderPass](Rendering.CommandBuffer.BeginRenderPass.md), SetRenderPassData.
