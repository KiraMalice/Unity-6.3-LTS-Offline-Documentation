---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CompositeCollider2D-offsetDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CompositeCollider2D-offsetDistance.html"
source_sha256: 0d4fe906899f6ba71f9f2e0561a102e1111f143c94c6c0d9ecef5d4d2f6b0293
---

# [CompositeCollider2D](CompositeCollider2D.md).offsetDistance

## Declaration

```csharp
public float offsetDistance;
```

### Description

Vertices are offset by this distance when compositing multiple physic shapes. Any vertices between shapes within this distance are combined.

Do not set the distance offset to higher than 1% of the Sprite's length, as this may result in a loss in detail when too many vertices are combined together.
