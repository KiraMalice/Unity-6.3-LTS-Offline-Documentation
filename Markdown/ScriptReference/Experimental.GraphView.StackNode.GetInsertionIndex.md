---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.StackNode.GetInsertionIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.StackNode.GetInsertionIndex.html"
source_sha256: 5c815bbf4dd560a2a3e9389cbba0a7e2ad37e2771a2cdca10935e8d54ceda8ad
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [StackNode](Experimental.GraphView.StackNode.md).GetInsertionIndex

## Declaration

```csharp
public int GetInsertionIndex(Vector2 worldPosition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| worldPosition | The world position to get an index from. |

### Returns

**int**
Returns the insertion index.

### Description

Retrieves the insertion index in the StackNode if an item is dropped at the specified world position.
