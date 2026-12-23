---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactFilter2D-useOutsideDepth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactFilter2D-useOutsideDepth.html"
source_sha256: af54af11358335622c54ac2115dbdeba1632a2fc371c3744c11b34d209f7de79
---

# [ContactFilter2D](ContactFilter2D.md).useOutsideDepth

## Declaration

```csharp
public bool useOutsideDepth;
```

### Description

Sets the contact filter to filter within the [minDepth](ContactFilter2D-minDepth.md) and [maxDepth](ContactFilter2D-maxDepth.md) range, or outside that range.

[useOutsideDepth](ContactFilter2D-useOutsideDepth.md) uses the range between [minDepth](ContactFilter2D-minDepth.md) and [maxDepth](ContactFilter2D-maxDepth.md) to filter depth.
Set `useOutsideDepth` to true to only return object depth outside that range.
Set `useOutsideDepth` to false to only return object depth within that range. It is false by default.  
  
Additional resources: [minDepth](ContactFilter2D-minDepth.md), [maxDepth](ContactFilter2D-maxDepth.md) & [useDepth](ContactFilter2D-useDepth.md).
