---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.OffMeshLink-costOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.OffMeshLink-costOverride.html"
source_sha256: fec154a194bb3e78f2ca90d0d5bbf659b3119b6671d374f55f11a4a3be042563
---

**Method group is Obsolete**

# [OffMeshLink](AI.OffMeshLink.md).costOverride

## Declaration

```csharp
Obsolete 

public float costOverride;
```

### Description

Modify pathfinding cost for the link.

When the costOverride value is non-negative the cost of moving over the OffMeshLink
is equivalent to the costOverride value times the Euclidean distance
between OffMeshLink end points.
