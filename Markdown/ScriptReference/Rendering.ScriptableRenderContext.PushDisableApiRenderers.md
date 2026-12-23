---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.PushDisableApiRenderers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.PushDisableApiRenderers.html"
source_sha256: 4aa0805fa9eda4eddd4c7ca14a56c391912f6e04e7bea60eca48c8c2986b88fd
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).PushDisableApiRenderers

## Declaration

```csharp
public static void PushDisableApiRenderers();
```

### Description

Prevent the immediate addition or removal of renderer scene nodes to the scene arrays. This protects against the creation of invalid indices or dangling pointers caused by changes to the scene arrays after the culling output has been computed.
