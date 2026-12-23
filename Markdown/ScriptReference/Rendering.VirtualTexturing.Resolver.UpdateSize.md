---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.VirtualTexturing.Resolver.UpdateSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.VirtualTexturing.Resolver.UpdateSize.html"
source_sha256: 48d0c5778d8af605bc21403f931d3aad51b31627455802255517565997e76f21
---

Virtual Texturing is experimental and not ready for production use. The feature and documentation might be changed or removed in the future.

# [Resolver](Rendering.VirtualTexturing.Resolver.md).UpdateSize

## Declaration

```csharp
public void UpdateSize(int width,
int height);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | Width of the texture passed in during [Process](Rendering.VirtualTexturing.Resolver.Process.md). |
| height | Height of the texture passed in during [Process](Rendering.VirtualTexturing.Resolver.Process.md). |

### Description

Update the internal buffers.

This function is should be called whenever the resolution of the feedback texture changes.
