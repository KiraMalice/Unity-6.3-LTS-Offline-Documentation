---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EntityId.CompareTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EntityId.CompareTo.html"
source_sha256: 754ff74217b3791357e2563d138251081fe14cae8a74a895e38c69c2ef6ba813
---

# [EntityId](EntityId.md).CompareTo

## Declaration

```csharp
public int CompareTo(EntityId other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The EntityId to compare against. |

### Returns

**int**
A negative value if this EntityId is less than the other, zero if they are equal, or a positive value if this EntityId is greater.

### Description

Compares this EntityId to another EntityId.

The ordering of `EntityId` values is arbitrary and does not reflect creation order or any other meaningful property. Do not rely on the comparison result for anything other than establishing a consistent ordering for data structures that require it (such as sorted collections).
