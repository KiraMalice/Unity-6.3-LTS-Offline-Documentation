---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.SceneStateHash-sceneObjectsHash.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.SceneStateHash-sceneObjectsHash.html"
source_sha256: 6a3bb530fc5e780f3d1c181c9a6623db5fc8fc6f12be03ea15e5ff8053092471
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [SceneStateHash](Experimental.Rendering.SceneStateHash.md).sceneObjectsHash

## Declaration

```csharp
public Hash128 sceneObjectsHash;
```

### Description

A hash representing the state of Scene objects.

This hash represents the state of:  
- Transforms of objects flagged as "Reflection Probe Static"  
- Light component's values.
