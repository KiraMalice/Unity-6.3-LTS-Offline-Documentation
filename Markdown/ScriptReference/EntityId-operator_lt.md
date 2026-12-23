---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EntityId-operator_lt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EntityId-operator_lt.html"
source_sha256: 8843654a0866f20f0d4aa3ea42c05f9839820b179ce4af626f48d3d4d63a14bd
---

# [EntityId](EntityId.md).operator <

## Declaration

```csharp
public static bool operator <(EntityId left,
EntityId right);
```

### Parameters

| Parameter | Description |
| --- | --- |
| left | The first EntityId to compare. |
| right | The second EntityId to compare. |

### Returns

**bool**
True if the first EntityId is less than the second; otherwise, false.

### Description

Determines whether the first EntityId is less than the second.

The ordering of `EntityId` values is arbitrary and does not reflect creation order or any other meaningful property. Do not rely on the comparison result for anything other than establishing a consistent ordering for data structures that require it.
