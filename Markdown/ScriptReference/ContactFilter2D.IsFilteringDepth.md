---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactFilter2D.IsFilteringDepth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactFilter2D.IsFilteringDepth.html"
source_sha256: 5cf6210762716d19b9126447ca1abcd1c8c565e13561f2f4a38a8c6a29646b90
---

# [ContactFilter2D](ContactFilter2D.md).IsFilteringDepth

## Declaration

```csharp
public bool IsFilteringDepth(GameObject obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The [GameObject](GameObject.md) used to check the z-position (depth) of [Transform.position](Transform-position.md). |

### Returns

**bool**
Returns true when `obj` is excluded by the filter and false if otherwise.

### Description

Checks if the [Transform](Transform.md) for `obj` is within the depth range to be filtered.

Filtering is defined as including or excluding objects based upon a specific condition. Depth filtering checks the z-position of a [GameObject](GameObject.md) [Transform.position](Transform-position.md) and includes it when it is within the depth range and excludes it if otherwise.
IsFilteringDepth returns true when [useDepth](ContactFilter2D-useDepth.md) is set to true and the `obj` transform's z-position is outside the depth defined by [minDepth](ContactFilter2D-minDepth.md) and [maxDepth](ContactFilter2D-maxDepth.md). This indicates the `obj` is filtered which means it should be excluded. IsFilteringDepth returns false if otherwise.
**Note:**: Setting [useOutsideDepth](ContactFilter2D-useOutsideDepth.md) to true inverts the function behavior and it returns opposite results.
Additional resources: [useDepth](ContactFilter2D-useDepth.md), ::ref:minDepth & [maxDepth](ContactFilter2D-maxDepth.md).
