---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderPickingResult-renderedPickingIndexCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderPickingResult-renderedPickingIndexCount.html"
source_sha256: cc709dbbc33f0cff04f347bdff2b0a4ecc004da59b3039d4617b3f92a7871f0e
---

# [RenderPickingResult](RenderPickingResult.md).renderedPickingIndexCount

## Declaration

```csharp
public int renderedPickingIndexCount;
```

### Description

The number of consecutive picking indices used during the current [RenderPickingCallback](HandleUtility.RenderPickingCallback.md).

If you return a [RenderPickingResult](RenderPickingResult.md) struct with 0 count, the rendering is considered a [RenderPickingResult.NoOperation](RenderPickingResult.NoOperation.md) and the resolve callback is not called, even if you did render something.
