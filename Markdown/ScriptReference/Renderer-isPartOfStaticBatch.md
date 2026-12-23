---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-isPartOfStaticBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-isPartOfStaticBatch.html"
source_sha256: 6e5a97d665c37d7af16deb189f59673937ceb2ffe1fb9adcaf6184bf0dab9b50
---

# [Renderer](Renderer.md).isPartOfStaticBatch

## Declaration

```csharp
public bool isPartOfStaticBatch;
```

### Description

Indicates whether the renderer is part of a [static batch](../Manual/static-batching.md) with other renderers.

Unity sets this flag after it generates the static batch that contains the renderer. Be aware that Unity generates static batches at different times for the Unity Player and Unity Editor:  
  
 \* **Unity Player**: Unity generates static batches for renderers in every scene at build time. This means that `Renderer.isPartOfStaticBatch` is always valid in a built application.
\* **Unity Editor**: Unity builds static batches for renderers in a scene only after it loads the scene in Play mode. This means that `Renderer.isPartOfStaticBatch` is only valid in the Unity Editor while in Play mode after Unity loads the scene that the renderer is in.
