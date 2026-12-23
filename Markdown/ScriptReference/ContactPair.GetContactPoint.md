---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPair.GetContactPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPair.GetContactPoint.html"
source_sha256: 236a89e3b42ca5c297f8a1f3307b34d6eb0b3f7745250a4b66a08ce34291372e
---

# [ContactPair](ContactPair.md).GetContactPoint

## Declaration

```csharp
public ref readonly ContactPairPoint GetContactPoint(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The [ContactPairPoint](ContactPairPoint.md) index. |

### Returns

**ContactPairPoint**
A reference or a copy of the [ContactPairPoint](ContactPairPoint.md) struct at `index`.

### Description

Gets the [ContactPairPoint](ContactPairPoint.md) at the provided `index` of this pair.

Can be used with the `ref readonly` keywords to avoid copying the whole struct on the stack.
