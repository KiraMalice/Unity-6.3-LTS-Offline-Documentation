---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D-composite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D-composite.html"
source_sha256: a802243e9f78c86e8a79952eaa54b679aed30fb1f45d46662f9cbeada3b7dca4
---

# [Collider2D](Collider2D.md).composite

## Declaration

```csharp
public CompositeCollider2D composite;
```

### Description

Get the [CompositeCollider2D](CompositeCollider2D.md) that is available to be attached to the collider.

Gets any [CompositeCollider2D](CompositeCollider2D.md) that this [Collider2D](Collider2D.md) would use if the Collider geometry is being composited using [Collider2D.compositeOperation](Collider2D-compositeOperation.md) or returns null if no [CompositeCollider2D](CompositeCollider2D.md) were available.  
  
Additional resources: [CompositeOperation](Collider2D.CompositeOperation.md) and [CompositeCollider2D](CompositeCollider2D.md).
