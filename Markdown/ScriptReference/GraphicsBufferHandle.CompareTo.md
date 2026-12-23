---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBufferHandle.CompareTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBufferHandle.CompareTo.html"
source_sha256: 273186459b14d2d6681154524f4462d257f3a39a269b98325c3c2ca0b843f7c2
---

# [GraphicsBufferHandle](GraphicsBufferHandle.md).CompareTo

## Declaration

```csharp
public int CompareTo(GraphicsBufferHandle other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The other `GraphicsBufferHandle` to compare with this instance. |

### Returns

**int**
An integer that represents the relative sort order positions of the current instance and the other `GraphicsBufferHandle`. Returns a negative integer if this instance precedes `other`. Returns a positive integer if this instance follows `other`. Returns zero if this instance and `other` have the same position in the sort order.

### Description

Compares this `GraphicsBufferHandle` with another to determine their relative positions in the sort order, according to their integer values.
