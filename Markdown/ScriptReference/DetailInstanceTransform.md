---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DetailInstanceTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DetailInstanceTransform.html"
source_sha256: 691f9e3698f3810c967c998cf030cae8a1335a1d5b2590e04777c89679cf751e
---

# DetailInstanceTransform

struct in
UnityEngine

/

Implemented in:[UnityEngine.TerrainModule](UnityEngine.TerrainModule.md)

## Declaration

```csharp

```

### Description

Describes the transform of a Terrain detail object.

Additional resources: [TerrainData.ComputeDetailInstanceTransforms](TerrainData.ComputeDetailInstanceTransforms.md).

### Properties

| Property | Description |
| --- | --- |
| [posX](DetailInstanceTransform-posX.md) | The X coordinate of the detail object in the Terrain's local space. To get the X in world space, add this value to position X of the Terrain. |
| [posY](DetailInstanceTransform-posY.md) | The Y coordinate of the detail object in the Terrain's local space. To get the Y in world space, add this value to position Y of the Terrain. |
| [posZ](DetailInstanceTransform-posZ.md) | The Z coordinate of the detail object in the Terrain's local space. To get the Z in world space, add this value to position Z of the Terrain. |
| [rotationY](DetailInstanceTransform-rotationY.md) | The angle, in radians, at which the detail object rotates around the Y-axis. |
| [scaleXZ](DetailInstanceTransform-scaleXZ.md) | The X and Z scale values of the detail object. These two values are always the same. |
| [scaleY](DetailInstanceTransform-scaleY.md) | The Y scale value of the detail object. |
