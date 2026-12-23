---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectInt.Overlaps.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectInt.Overlaps.html"
source_sha256: addb62fb62c404ecd9638444eb1b50c6386f9e1b1eb0a25167a0da2b4bafbfa6
---

# [RectInt](RectInt.md).Overlaps

## Declaration

```csharp
public bool Overlaps(RectInt other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | Other rectangle to test overlapping with. |

### Returns

**bool**
True if the other rectangle overlaps this one.

### Description

RectInts overlap if each RectInt Contains a shared point.
