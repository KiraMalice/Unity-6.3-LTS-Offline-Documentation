---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactFilter2D-minDepth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactFilter2D-minDepth.html"
source_sha256: 2049365e745b4a19cb574b52aa12d978652f811b3ffa5464501ac1819fdd4333
---

# [ContactFilter2D](ContactFilter2D.md).minDepth

## Declaration

```csharp
public float minDepth;
```

### Description

Sets the contact filter to filter the results to only include [Collider2D](Collider2D.md) with a Z coordinate (depth) greater than this value.

This is only used if [useDepth](ContactFilter2D-useDepth.md) is true. If the `minDepth` is set to -[Mathf.Infinity](Mathf.Infinity.md) or [Mathf.Infinity](Mathf.Infinity.md) then the lowest possible depth is used.  
  
Additional resources: [Transform](Transform.md).
