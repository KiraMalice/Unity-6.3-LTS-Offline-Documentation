---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SkinnedMeshRenderer.SetBlendShapeWeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SkinnedMeshRenderer.SetBlendShapeWeight.html"
source_sha256: 9463b996c04886d63a92f854217091d86e3fbd4b07abda8cdb3ff6b41f32b742
---

# [SkinnedMeshRenderer](SkinnedMeshRenderer.md).SetBlendShapeWeight

[Switch to Manual](../Manual/class-SkinnedMeshRenderer.md "Go to SkinnedMeshRenderer Component in the Manual")

## Declaration

```csharp
public void SetBlendShapeWeight(int index,
float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the BlendShape to modify. Index must be smaller than the [Mesh.blendShapeCount](Mesh-blendShapeCount.md) of the Mesh attached to this Renderer. |
| value | The weight for this BlendShape. |

### Description

Sets the weight of a BlendShape for this Renderer.

The weight of a BlendShape represents how much the Mesh has been blended (or morphed) from its original shape to a target BlendShape (another Mesh containing the same topology, but with different vertex positions than the original). The BlendShape weight range includes values between the minimum and the maximum weights defined in the model.  
  
Additional resources: [GetBlendShapeWeight](SkinnedMeshRenderer.GetBlendShapeWeight.md).
