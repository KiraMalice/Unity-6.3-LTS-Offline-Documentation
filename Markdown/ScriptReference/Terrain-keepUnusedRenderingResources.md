---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-keepUnusedRenderingResources.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-keepUnusedRenderingResources.html"
source_sha256: 5217291ea4883629d5e570742680f553b518a7c5e64ef5e5ffcd3be1359b77fd
---

# [Terrain](Terrain.md).keepUnusedRenderingResources

## Declaration

```csharp
public bool keepUnusedRenderingResources;
```

### Description

Defines whether Unity frees per-Camera rendering resources for the Terrain when those resources aren't in use after a certain number of frames.

By default, this property is `false`, which implies that Unity deletes these rendering resources from memory if the Camera they're associated with hasn't rendered for 100 frames. You might sometimes not want this behavior because the next time these resources are required (for example, when that Camera starts to render again), you must reallocate them, which can negatively impact performance. In such cases, set this property to `true` to keep those resources in memory unless the Camera they're associated with is destroyed. You can also use [Terrain.SetKeepUnusedCameraRenderingResources](Terrain.SetKeepUnusedCameraRenderingResources.md) and [Terrain.GetKeepUnusedCameraRenderingResources](Terrain.GetKeepUnusedCameraRenderingResources.md) to configure the setting for a specific Camera.  
  
The value is not serialized with Terrain component.
