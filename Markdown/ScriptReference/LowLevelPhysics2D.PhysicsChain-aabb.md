---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsChain-aabb.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsChain-aabb.html"
source_sha256: be47af4d0dabfc0b1e9bff3f91e8f96d0f6cf81c64dfcb822cefbd355588b049
---

# [PhysicsChain](LowLevelPhysics2D.PhysicsChain.md).aabb

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsAABB aabb;
```

### Description

Get the world AABB that bounds this chain.
The bounds of the shape is inflated slightly due to speculative collision detection.
The inflation is smaller on Static shape types however it is not zero due to time-of-impact collision detection.
If an exact AABB is required then you can retrieve that via the shape geometry.
