---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D-compositeOperation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D-compositeOperation.html"
source_sha256: af58df8268b058e796c7b62755b069fa7fcd8eb806d292c35da437542e0969db
---

# [Collider2D](Collider2D.md).compositeOperation

## Declaration

```csharp
public Collider2D.CompositeOperation compositeOperation;
```

### Description

The composite operation to be used by a [CompositeCollider2D](CompositeCollider2D.md).

A [CompositeCollider2D](CompositeCollider2D.md) is used when the composite operation is anything other than [Collider2D.CompositeOperation.None](Collider2D.CompositeOperation.None.md).  
  
When a [CompositeCollider2D](CompositeCollider2D.md) is used, the Collider geometry is merged together using this composite operation with any other Colliders using the same [CompositeCollider2D](CompositeCollider2D.md). The composite operation order is controlled with [Collider2D.compositeOrder](Collider2D-compositeOrder.md).  
  
**NOTE:** When a [CompositeCollider2D](CompositeCollider2D.md) is used, the Editor will ignore and not show the [Collider2D.sharedMaterial](Collider2D-sharedMaterial.md), [Collider2D.isTrigger](Collider2D-isTrigger.md) & [Collider2D.usedByEffector](Collider2D-usedByEffector.md) properties. The same properties on the [CompositeCollider2D](CompositeCollider2D.md) will be used instead. You should set these properties on the [CompositeCollider2D](CompositeCollider2D.md) instead. Also, this property is only available with the [BoxCollider2D](BoxCollider2D.md), [PolygonCollider2D](PolygonCollider2D.md), [CircleCollider2D](CircleCollider2D.md) and [CapsuleCollider2D](CapsuleCollider2D.md).  
  
Additional resources: [Collider2D.compositeOperation](Collider2D-compositeOperation.md), [Collider2D.compositeOrder](Collider2D-compositeOrder.md) and [CompositeCollider2D](CompositeCollider2D.md).
