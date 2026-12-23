---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D-compositeOrder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D-compositeOrder.html"
source_sha256: 1a5fd1a620ef8f53e5e8fde6a6d92b746b3f41da99a2d0a5914f9da3088bfd37
---

# [Collider2D](Collider2D.md).compositeOrder

## Declaration

```csharp
public int compositeOrder;
```

### Description

The composite operation order to be used when a [CompositeCollider2D](CompositeCollider2D.md) is used.

When this [Collider2D](Collider2D.md) is using any composite operation other than [Collider2D.CompositeOperation.None](Collider2D.CompositeOperation.None.md), the composite operation uses the previous composite operation results on the [CompositeCollider2D](CompositeCollider2D.md) as the input and applies this [Collider2D](Collider2D.md) geometry using its selected [Collider2D.compositeOperation](Collider2D-compositeOperation.md).  
  
The composite order is a simple integer value that is first sorted into ascending order by the [CompositeCollider2D](CompositeCollider2D.md) before it applies the composite operations with the lowest value being executed first in order up to the highest values. When the composite order values are identical, the order is undefined. When using only [Collider2D.CompositeOperation.Merge](Collider2D.CompositeOperation.Merge.md) operations, this order is irrelevant to the final result.  
  
Using this order, it is possible to control which previous [Collider2D](Collider2D.md) that are also using the [CompositeCollider2D](CompositeCollider2D.md) are affected by this composite operation.  
  
**NOTE:** After sorting the composite order for all [Collider2D](Collider2D.md), the first composite operation of [Collider2D.CompositeOperation.Merge](Collider2D.CompositeOperation.Merge.md) will always used, independent of that [Collider2D.compositeOperation](Collider2D-compositeOperation.md) property setting. This is due to the fact that the first operation has no input geometry for the operation to complete and only the merge (OR) composite operation results in any geometry!  
  
Additional resources: [CompositeOperation](Collider2D.CompositeOperation.md), [Collider2D.compositeOperation](Collider2D-compositeOperation.md) and [CompositeCollider2D](CompositeCollider2D.md).
