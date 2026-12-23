---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshLinkData-costModifier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshLinkData-costModifier.html"
source_sha256: dead23fc7bb015d80e45acf89985f3ef90c6f3a9cf09d2158d0b967311bec992
---

# [NavMeshLinkData](AI.NavMeshLinkData.md).costModifier

## Declaration

```csharp
public float costModifier;
```

### Description

If positive, overrides the pathfinder cost to traverse the link.

When searching for a path this cost multiplies the Euclidean distance between the link end points when scoring the link. If the value is negative, the default cost based on area type is used. The value must be >= 1.0.
