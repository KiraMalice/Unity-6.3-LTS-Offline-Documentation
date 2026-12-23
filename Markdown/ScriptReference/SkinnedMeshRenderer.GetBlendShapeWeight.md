---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SkinnedMeshRenderer.GetBlendShapeWeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SkinnedMeshRenderer.GetBlendShapeWeight.html"
source_sha256: 1e27d91a7cacac48618db187626d51c2557cc075a9fb0d5e912348a1234493f4
---

# [SkinnedMeshRenderer](SkinnedMeshRenderer.md).GetBlendShapeWeight

[Switch to Manual](../Manual/class-SkinnedMeshRenderer.md "Go to SkinnedMeshRenderer Component in the Manual")

## Declaration

```csharp
public float GetBlendShapeWeight(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the BlendShape whose weight you want to retrieve. Index must be smaller than the [Mesh.blendShapeCount](Mesh-blendShapeCount.md) of the Mesh attached to this Renderer. |

### Returns

**float**
The weight of the BlendShape.

### Description

Returns the weight of a BlendShape for this Renderer.

The weight of a BlendShape represents how much the Mesh has been blended (or morphed) from its original shape to a target BlendShape (another Mesh containing the same topology, but with different vertex positions than the original). The BlendShape weight range includes values between the minimum and the maximum weights defined in the model.  
  
Additional resources: [SetBlendShapeWeight](SkinnedMeshRenderer.SetBlendShapeWeight.md).
