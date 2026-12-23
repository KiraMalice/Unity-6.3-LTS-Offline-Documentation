---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.OptimizeReorderVertexBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.OptimizeReorderVertexBuffer.html"
source_sha256: 872f9dc883d73ce8e05bc582ac735f23228f6ed04eb602750b4af2024628acc8
---

# [Mesh](Mesh.md).OptimizeReorderVertexBuffer

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void OptimizeReorderVertexBuffer();
```

### Description

Optimizes the vertices of the Mesh to improve rendering performance.

This function causes the vertices of the mesh to be reordered internally in an attempt to improve vertex cache utilisation on the graphics hardware and thus rendering performance. This operation can take a few seconds or more for complex meshes and should only be used where the ordering of the vertices is not significant as it will change - the order of the geometry itself is unaffected.  
  
You should only use this function on meshes you generate procedurally in code, for regular mesh assets it is called automatically by the import pipeline when 'Optimize Mesh' is enabled in the mesh importer settings.  
  
Additional resources: [Optimize](Mesh.Optimize.md), [OptimizeIndexBuffers](Mesh.OptimizeIndexBuffers.md)

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Mesh mesh = gameObject.GetComponent<MeshFilter>().mesh;
        mesh.OptimizeReorderVertexBuffer();
    }
}
```
