---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactFilter2D.IsFilteringTrigger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactFilter2D.IsFilteringTrigger.html"
source_sha256: 3181e7afb1a0dd71fda67aa415840e3d7f035cb8df1727aaf4f565602e307251
---

# [ContactFilter2D](ContactFilter2D.md).IsFilteringTrigger

## Declaration

```csharp
public bool IsFilteringTrigger(Collider2D collider);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collider | The [Collider2D](Collider2D.md) used to check for a trigger. |

### Returns

**bool**
Returns true when `collider` is excluded by the filter and false if otherwise.

### Description

Checks if the `collider` is a trigger and should be filtered by the [useTriggers](ContactFilter2D-useTriggers.md) to be filtered.

Filtering is defined as including or excluding objects based upon a specific condition. Trigger filtering checks the [Collider.isTrigger](Collider-isTrigger.md) and includes it if triggers are being used and excludes it otherwise.
IsFilteringTriggers returns true when [useTriggers](ContactFilter2D-useTriggers.md) is set to false and [Collider.isTrigger](Collider-isTrigger.md) is true. This indicates the `collider` is filtered which means it should be excluded. IsFilteringTriggers returns false if otherwise.  
  
Additional resources: [useTriggers](ContactFilter2D-useTriggers.md).
