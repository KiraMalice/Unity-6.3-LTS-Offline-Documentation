---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildDebugFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildDebugFlags.html"
source_sha256: 4efb604c5c5a90cd52ccfe7c776d7ca1464f33f037d7b709ec973823b636ec3b
---

# NavMeshBuildDebugFlags

enumeration

## Declaration

```csharp

```

### Description

Bitmask used for operating with debug data from the NavMesh build process.

Used in two situations:

- within [NavMeshBuildSettings.debug](AI.NavMeshBuildSettings-debug.md) to specify which debug data to retain after the build process has completed, preserving the world position and orientation;
- as a parameter of [NavMeshEditorHelpers.DrawBuildDebug](AI.NavMeshEditorHelpers.DrawBuildDebug.md) to control which of the available debug data types to display for a specified NavMesh.

Additional resources: [NavMeshBuildSettings](AI.NavMeshBuildSettings.md).

### Properties

| Property | Description |
| --- | --- |
| [None](AI.NavMeshBuildDebugFlags.None.md) | No debug data from the NavMesh build process is taken into consideration. |
| [InputGeometry](AI.NavMeshBuildDebugFlags.InputGeometry.md) | The triangles of all the geometry that is used as a base for computing the new NavMesh. |
| [Voxels](AI.NavMeshBuildDebugFlags.Voxels.md) | The voxels produced by rasterizing the source geometry into walkable and unwalkable areas. |
| [Regions](AI.NavMeshBuildDebugFlags.Regions.md) | The segmentation of the traversable surfaces into smaller areas necessary for producing simple polygons. |
| [RawContours](AI.NavMeshBuildDebugFlags.RawContours.md) | The contours that follow precisely the edges of each surface region. |
| [SimplifiedContours](AI.NavMeshBuildDebugFlags.SimplifiedContours.md) | Contours bounding each of the surface regions, described through fewer vertices and straighter edges compared to RawContours. |
| [PolygonMeshes](AI.NavMeshBuildDebugFlags.PolygonMeshes.md) | Meshes of convex polygons constructed within the unified contours of adjacent regions. |
| [PolygonMeshesDetail](AI.NavMeshBuildDebugFlags.PolygonMeshesDetail.md) | The triangulated meshes with height details that better approximate the source geometry. |
| [All](AI.NavMeshBuildDebugFlags.All.md) | All debug data from the NavMesh build process is taken into consideration. |
