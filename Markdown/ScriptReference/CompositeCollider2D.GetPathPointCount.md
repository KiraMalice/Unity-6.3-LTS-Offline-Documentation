---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CompositeCollider2D.GetPathPointCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CompositeCollider2D.GetPathPointCount.html"
source_sha256: b4851687c7042885f8d7a3df8574e731781610f6f72cdec28a3dc7beca945b79
---

# [CompositeCollider2D](CompositeCollider2D.md).GetPathPointCount

## Declaration

```csharp
public int GetPathPointCount(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the path from 0 to [pathCount](CompositeCollider2D-pathCount.md) minus 1. |

### Returns

**int**
Returns the number of points in the path specified by `index`.

### Description

Gets the number of points in the specified path from the Collider by its index.

Additional resources: [GetPath](CompositeCollider2D.GetPath.md) & [pathCount](CompositeCollider2D-pathCount.md).
