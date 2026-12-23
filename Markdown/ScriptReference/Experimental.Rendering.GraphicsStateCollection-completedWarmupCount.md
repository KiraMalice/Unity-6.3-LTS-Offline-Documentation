---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection-completedWarmupCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection-completedWarmupCount.html"
source_sha256: 26c8831b0665ff033112990df2b5f3a179289de0ad5d61dae2b5912ea22bce8a
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).completedWarmupCount

## Declaration

```csharp
public int completedWarmupCount;
```

### Description

The number of shader variant state permutations that have been warmed up.

When a graphics state for a shader variant is "warmed up", the associated GPU representation has been created.
Additional resources: [isWarmedUp](Experimental.Rendering.GraphicsStateCollection-isWarmedUp.md), [WarmUp](Experimental.Rendering.GraphicsStateCollection.WarmUp.md).
