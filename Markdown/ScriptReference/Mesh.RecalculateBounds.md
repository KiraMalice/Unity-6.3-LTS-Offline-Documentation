---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.RecalculateBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.RecalculateBounds.html"
source_sha256: ce56cff530c0db5caf7a0c1ab360a00103728fb0b8d4b46d21fbb3b0cdd428a9
---

# [Mesh](Mesh.md).RecalculateBounds

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void RecalculateBounds(Rendering.MeshUpdateFlags flags = MeshUpdateFlags.Default);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | Flags controlling the function behavior, see [MeshUpdateFlags](Rendering.MeshUpdateFlags.md). |

### Description

Recalculate the bounding volume of the Mesh and all of its sub-meshes with the vertex data.

After modifying vertices you should call this function to ensure the bounding volume is correct.
Assigning [triangles](Mesh-triangles.md) automatically recalculates the bounding volume.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Mesh mesh = GetComponent<MeshFilter>().mesh;
        mesh.RecalculateBounds();
    }
}
```

Unity can only recalculate the bounding volume for Meshes that use the default [VertexAttributeFormat.Float32](Rendering.VertexAttributeFormat.Float32.md) vertex position format. If your Mesh uses a non-standard vertex position data format, you must assign the [bounds](Mesh-bounds.md) manually.  
  
The bounds of a [SkinnedMeshRenderer](SkinnedMeshRenderer.md) cannot be recalculated, and can only be changed by setting the SkinnedMeshRenderer.localBounds manually.  
  
Additional resources: [bounds](Mesh-bounds.md).
