---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildSourceShape.ModifierBox.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildSourceShape.ModifierBox.html"
source_sha256: f5453aa32e1fd2d2cc25dbb70ac99745326f968611df1e2218a0a658760980bd
---

# [NavMeshBuildSourceShape](AI.NavMeshBuildSourceShape.md).ModifierBox

## Declaration

```csharp

```

### Description

Describes a ModifierBox source for use with [NavMeshBuildSource](AI.NavMeshBuildSource.md).

This shape changes the area type of the walkable surface inside the box. Because this modification happens in a voxel representation of the scene, NavMesh does not follow the outline of the box precisely. If several ModifierBoxes overlap, and have different area types, the area type with the highest index takes precedence. A ModifierBox that you set to Not Walkable takes precedence over any other ModifierBoxes, regardless of their area type. This is useful when you need to block out an area.  
  
Additional resources: [Areas and Costs](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/AreasAndCosts.html).
