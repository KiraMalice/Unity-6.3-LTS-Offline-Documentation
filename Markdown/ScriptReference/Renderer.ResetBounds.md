---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer.ResetBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer.ResetBounds.html"
source_sha256: a37c99cf44860feac43b72e8b9c34d7fe6fab9d3c75f76854379d6b4c159f16c
---

# [Renderer](Renderer.md).ResetBounds

## Declaration

```csharp
public void ResetBounds();
```

### Description

Reset custom world space bounds.

After you have set up custom world space bounding volume override with [bounds](Renderer-bounds.md),
you can remove it with `ResetBounds`. This makes the renderer use default world space
bounding volume.
