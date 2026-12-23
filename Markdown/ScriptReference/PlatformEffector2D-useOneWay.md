---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlatformEffector2D-useOneWay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlatformEffector2D-useOneWay.html"
source_sha256: c4779c841e794dcaad30f5e294b7ab1fe602355c3d93bd05cac5cbe8c4e31b84
---

# [PlatformEffector2D](PlatformEffector2D.md).useOneWay

## Declaration

```csharp
public bool useOneWay;
```

### Description

Should the one-way collision behaviour be used?

When true, collisions are only allowed when the linear velocity, transformed into the local-space of the target [Collider2D](Collider2D.md), are less than zero. For [Collider2D](Collider2D.md) that are not rotated in Z, this equates to a vertical velocity less than zero.  
  
Additional resources: [useOneWayGrouping](PlatformEffector2D-useOneWayGrouping.md).
