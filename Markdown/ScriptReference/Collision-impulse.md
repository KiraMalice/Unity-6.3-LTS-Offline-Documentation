---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision-impulse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision-impulse.html"
source_sha256: 74ecd75dad6fea7fb2656f4e3448d41c14c042c4f87fcb19833c5c8c9ea683b0
---

# [Collision](Collision.md).impulse

## Declaration

```csharp
public Vector3 impulse;
```

### Description

The total impulse applied to this contact pair to resolve the collision.

The total impulse is obtained by summing up impulses applied at all contact points in this collision pair. To work out the total force applied you can divide the total impulse by the last frame's fixedDeltaTime.
