---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EntityId-operator_.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EntityId-operator_.html"
source_sha256: 390ce2427016fdaee5cdc4eeb8dea0ffbbf91f12d14ea4d31862100b6b0f8a03
---

# [EntityId](EntityId.md).Unknown operator

## Declaration

```csharp
public static bool Unknown operator(EntityId left,
EntityId right);
```

### Parameters

| Parameter | Description |
| --- | --- |
| left | The first EntityId to compare. |
| right | The second EntityId to compare. |

### Returns

**bool**
True if the first EntityId is less than or equal to the second; otherwise, false.

### Description

Determines whether the first EntityId is less than or equal to the second.

The ordering of `EntityId` values is arbitrary and does not reflect creation order or any other meaningful property. Do not rely on the comparison result for anything other than establishing a consistent ordering for data structures that require it.
