---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh-skinWeightBufferLayout.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh-skinWeightBufferLayout.html"
source_sha256: 026ea5b7d28b6f53f7275a38ea4db7cf54153d6056e2c4da06f5f1e7169af392
---

# [Mesh](Mesh.md).skinWeightBufferLayout

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public SkinWeights skinWeightBufferLayout;
```

### Description

The dimension of data in the bone weight buffer.

This value describes the layout of data in the mesh's bone weight buffer. It depends on how many bones that affect each vertex in the mesh.

```csharp
using UnityEngine;
public class Example : MonoBehaviour
{
    void Start()
    {
        Mesh mesh = GetComponent<MeshFilter>().mesh;
        if(mesh.skinWeightBufferLayout == SkinWeights.FourBones)
        {
            Debug.Log("Mesh is using four bones per vertex");
        }
    }
}
```

Additional resources: [Mesh.GetBoneWeightBuffer](Mesh.GetBoneWeightBuffer.md).
