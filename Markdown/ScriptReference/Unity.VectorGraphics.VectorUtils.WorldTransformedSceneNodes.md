---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.WorldTransformedSceneNodes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.WorldTransformedSceneNodes.html"
source_sha256: 66cfa12b12976ac7d726e976a23bba787bebd17177ca2c41a4e0ae6c4104b464
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).WorldTransformedSceneNodes

## Declaration

```csharp
public static IEnumerable<SceneNodeWorldTransform> WorldTransformedSceneNodes(Unity.VectorGraphics.SceneNode root,
Dictionary<SceneNode,float> nodeOpacities);
```

### Parameters

| Parameter | Description |
| --- | --- |
| root | The starting node of the hierarchy |
| nodeOpacities | Storage for the resulting node opacities, may be null |

### Returns

**IEnumerable<SceneNodeWorldTransform>**
An enumeration of every node with their pre-computed world transforms, opacities and paths.

### Description

Iterates through every nodes under a root with computed transform and opacities.
