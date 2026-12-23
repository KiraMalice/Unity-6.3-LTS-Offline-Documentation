---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TreeInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TreeInstance.html"
source_sha256: 1b9bd89450b8fc1f5f2101a940118f5221815ac4970346ea1601e0b9bf248192
---

# TreeInstance

struct in
UnityEngine

/

Implemented in:[UnityEngine.TerrainModule](UnityEngine.TerrainModule.md)

## Declaration

```csharp

```

### Description

Contains information about a tree placed in the Terrain game object.

This struct can be accessed from the TerrainData Object.

### Properties

| Property | Description |
| --- | --- |
| [color](TreeInstance-color.md) | Color of this instance. |
| [heightScale](TreeInstance-heightScale.md) | Height scale of this instance (compared to the prototype's size). |
| [lightmapColor](TreeInstance-lightmapColor.md) | Lightmap color calculated for this instance. |
| [position](TreeInstance-position.md) | The position of the tree in the local space of the terrain. The value is a Vector3 clamped to 0-1, and describes a percentage of the terrain width, length, and height. |
| [prototypeIndex](TreeInstance-prototypeIndex.md) | Index of this instance in the TerrainData.treePrototypes array. |
| [rotation](TreeInstance-rotation.md) | Read-only.Rotation of the tree on X-Z plane (in radians). |
| [widthScale](TreeInstance-widthScale.md) | Width scale of this instance (compared to the prototype's size). |
