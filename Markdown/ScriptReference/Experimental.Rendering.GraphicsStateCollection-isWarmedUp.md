---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection-isWarmedUp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection-isWarmedUp.html"
source_sha256: f725d4908137f0723c27809d711062e38061261a8f524d22f31ac1d1ebafa87a
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).isWarmedUp

## Declaration

```csharp
public bool isWarmedUp;
```

### Description

Flag indicating if the collection is completely warmed up.

When a collection is "warmed up", all the GPU representations of the shader variants and graphics states in the collection will have been created.
This is the case when [completedWarmupCount](Experimental.Rendering.GraphicsStateCollection-completedWarmupCount.md) is equal to [totalGraphicsStateCount](Experimental.Rendering.GraphicsStateCollection-totalGraphicsStateCount.md).
Additional resources: [WarmUp](Experimental.Rendering.GraphicsStateCollection.WarmUp.md), [completedWarmupCount](Experimental.Rendering.GraphicsStateCollection-completedWarmupCount.md).
