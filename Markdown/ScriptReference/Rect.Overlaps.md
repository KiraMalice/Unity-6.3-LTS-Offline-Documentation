---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rect.Overlaps.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rect.Overlaps.html"
source_sha256: d2e2e50f743dc7708d608c60dfa05f57f105b58b3ca8040b56229fb478025ab7
---

# [Rect](Rect.md).Overlaps

## Declaration

```csharp
public bool Overlaps(Rect other);
```

## Declaration

```csharp
public bool Overlaps(Rect other,
bool allowInverse);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | Other rectangle to test overlapping with. |
| allowInverse | Does the test allow the widths and heights of the Rects to be negative? |

### Description

Returns true if the other rectangle overlaps this one. If `allowInverse` is present and true, the widths and heights of the Rects are allowed to take negative values (ie, the min value is greater than the max), and the test will still work.
