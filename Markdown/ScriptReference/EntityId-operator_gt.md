---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EntityId-operator_gt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EntityId-operator_gt.html"
source_sha256: 034239de5f6855949af7c36e36bb3af222b139eaade7977a26616a52afbd6b47
---

# [EntityId](EntityId.md).operator >

## Declaration

```csharp
public static bool operator >(EntityId left,
EntityId right);
```

### Parameters

| Parameter | Description |
| --- | --- |
| left | The first EntityId to compare. |
| right | The second EntityId to compare. |

### Returns

**bool**
True if the first EntityId is greater than the second; otherwise, false.

### Description

Determines whether the first EntityId is greater than the second.

The ordering of `EntityId` values is arbitrary and does not reflect creation order or any other meaningful property. Do not rely on the comparison result for anything other than establishing a consistent ordering for data structures that require it.
