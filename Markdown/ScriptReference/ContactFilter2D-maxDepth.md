---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactFilter2D-maxDepth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactFilter2D-maxDepth.html"
source_sha256: 19390f2b597f694b98f85412dc6f44918b9466957d77e3a6992a45efaa0cc315
---

# [ContactFilter2D](ContactFilter2D.md).maxDepth

## Declaration

```csharp
public float maxDepth;
```

### Description

Sets the contact filter to filter the results to only include [Collider2D](Collider2D.md) with a Z coordinate (depth) less than this value.

This is only used if [useDepth](ContactFilter2D-useDepth.md) is true. If the `maxDepth` is set to -[Mathf.Infinity](Mathf.Infinity.md) or [Mathf.Infinity](Mathf.Infinity.md) then the highest possible depth is used.  
  
Additional resources: [Transform](Transform.md).
