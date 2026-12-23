---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsAABB-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsAABB-ctor.html"
source_sha256: 7cfefb0b868d9038ed0a5cfd9a82618290244aa369062b027ca8c0cb5408839d
---

# PhysicsAABB Constructor

## Declaration

```csharp
public PhysicsAABB(Vector2 lowerBound,
Vector2 upperBound);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lowerBound | The lower-left bounding vertex. This should be equal to or lower than . |
| upperBound | The upper-right bounding vertex. This should be equal to or above . |

### Description

Create an axis-aligned bounding-box with the specified bounds.
