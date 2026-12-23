---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CullingGroup-targetCamera.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CullingGroup-targetCamera.html"
source_sha256: 61a198f6bd290d6c80e4e6bdb307de05d47f789db5a102bbde44b87a1c413e8d
---

# [CullingGroup](CullingGroup.md).targetCamera

## Declaration

```csharp
public Camera targetCamera;
```

### Description

Locks the CullingGroup to a specific camera.

If targetCamera is assigned then the bounding spheres will only be culled from the perspective of that camera.
