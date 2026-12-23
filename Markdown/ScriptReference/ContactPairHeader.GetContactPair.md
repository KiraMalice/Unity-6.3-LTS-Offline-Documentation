---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPairHeader.GetContactPair.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPairHeader.GetContactPair.html"
source_sha256: 2e7b56697aa3b8c08f5796c15bcb47d9f0671e9e13ecc6efa77108d47cb83d2a
---

# [ContactPairHeader](ContactPairHeader.md).GetContactPair

## Declaration

```csharp
public ref readonly ContactPair GetContactPair(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The [ContactPair](ContactPair.md) index. |

### Returns

**ContactPair**
A reference or a copy of the [ContactPair](ContactPair.md) struct at `index`.

### Description

Gets the [ContactPair](ContactPair.md) at `index` of this pair header.

Can be used with the `ref readonly` keyword to avoid copying the whole struct.
