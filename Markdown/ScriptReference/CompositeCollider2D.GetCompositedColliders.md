---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CompositeCollider2D.GetCompositedColliders.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CompositeCollider2D.GetCompositedColliders.html"
source_sha256: 5c1f4ec421ac16aa36d19b1fbcb83975e47f7eeb4a52bb2d3028ffa97e3b72b1
---

# [CompositeCollider2D](CompositeCollider2D.md).GetCompositedColliders

## Declaration

```csharp
public int GetCompositedColliders(List<Collider2D> colliders);
```

### Parameters

| Parameter | Description |
| --- | --- |
| colliders | A list of Collider2D that are being composited. |

### Returns

**int**
The number of colliders returned.

### Description

When any [Collider2D](Collider2D.md) is using any composite operation other than [Collider2D.CompositeOperation.None](Collider2D.CompositeOperation.None.md) then it is used by this [CompositeCollider2D](CompositeCollider2D.md).

The order of the [Collider2D](Collider2D.md) returned is sorted into ascending composite order as defined by [Collider2D.compositeOrder](Collider2D-compositeOrder.md).  
  
Additional resources: [Collider2D.compositeOperation](Collider2D-compositeOperation.md) and [Collider2D.compositeOrder](Collider2D-compositeOrder.md).
