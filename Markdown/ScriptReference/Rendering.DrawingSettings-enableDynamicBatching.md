---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.DrawingSettings-enableDynamicBatching.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.DrawingSettings-enableDynamicBatching.html"
source_sha256: 420da1599a8efacc26d84b45f85796a2a91697b25de8e6084906d4aff4fe88e7
---

# [DrawingSettings](Rendering.DrawingSettings.md).enableDynamicBatching

## Declaration

```csharp
public bool enableDynamicBatching;
```

### Description

Controls whether dynamic batching is enabled.

Dynamic batching is disabled by default since in general case it has issues (e.g. with multi-pass shaders).  
  
Additional resources: ScriptableRenderContext.DrawRenderers.
