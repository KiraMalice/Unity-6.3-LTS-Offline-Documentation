---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetBoneWeightBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetBoneWeightBuffer.html"
source_sha256: de67d7ef088504848dc9138c909dd65c2ccb8fac872f97d1d1bfc5d4d877f553
---

# [Mesh](Mesh.md).GetBoneWeightBuffer

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public GraphicsBuffer GetBoneWeightBuffer(SkinWeights layout);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layout | Which buffer to access, based on maximum bones per vertex. |

### Returns

**GraphicsBuffer**
The bone weight data as a [GraphicsBuffer](GraphicsBuffer.md).

### Description

Retrieves a [GraphicsBuffer](GraphicsBuffer.md) that provides direct read and write access to GPU bone weight data.

The buffer that this function returns is called the bone weight buffer. It contains indices and weights to use for skinning.  
  
To know which buffer the mesh is using, call [skinWeightBufferLayout](Mesh-skinWeightBufferLayout.md).  
  
It is possible to access the buffer with a lower SkinWeigts setting, for instance a mesh with [SkinWeights.Unlimited](SkinWeights.Unlimited.md) can be accessed with [SkinWeights.FourBones](SkinWeights.FourBones.md) and [SkinWeights.TwoBones](SkinWeights.TwoBones.md). However, a mesh with [SkinWeights.FourBones](SkinWeights.FourBones.md) can not be accessed using [SkinWeights.Unlimited](SkinWeights.Unlimited.md).  
  
[Mesh.isReadable](Mesh-isReadable.md) does not need to be `true` to access this data.  
  
After using this buffer, you should dispose of it.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    public Mesh mesh;
    public ComputeShader computeShader;

    void Start()
    {
        // Fetch GraphicsBuffer with Bone Weight data
        var boneWeightBuffer = mesh.GetBoneWeightBuffer(mesh.skinWeightBufferLayout);

        // Set Bone Weight data to a compute shader
        computeShader.SetBuffer(0, "BoneWeightBuffer", boneWeightBuffer);

        // Dispatch compute shader and access Bone Weight data on the GPU
        computeShader.Dispatch(0, 64, 1, 1);

        // Dispose of GraphicsBuffer to avoid leaking memory
        boneWeightBuffer .Dispose();
    }

}
```

Additional resources: Mesh.skinWeightsBufferLayout, [Mesh.GetBlendShapeBuffer](Mesh.GetBlendShapeBuffer.md)
