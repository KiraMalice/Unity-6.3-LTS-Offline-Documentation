---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.OptimizeIndexBuffers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.OptimizeIndexBuffers.html"
source_sha256: d3b548669b228ed3ce69baf288d39a1a84305ac2a70dc0bea90ecbfb874a00b3
---

# [Mesh](Mesh.md).OptimizeIndexBuffers

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void OptimizeIndexBuffers();
```

### Description

Optimizes the geometry of the Mesh to improve rendering performance.

This function causes the geometry of the mesh to be reordered internally in an attempt to improve vertex cache utilisation on the graphics hardware and thus rendering performance. This operation can take a few seconds or more for complex meshes and should only be used where the ordering of the geometry is not significant as it will change - the order of the vertices in the mesh is unaffected.  
  
You should only use this function on meshes you generate procedurally in code, for regular mesh assets it is called automatically by the import pipeline when 'Optimize Mesh' is enabled in the mesh importer settings.  
  
Additional resources: [Optimize](Mesh.Optimize.md), [OptimizeReorderVertexBuffer](Mesh.OptimizeReorderVertexBuffer.md)

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Mesh mesh = gameObject.GetComponent<MeshFilter>().mesh;
        mesh.OptimizeIndexBuffers();
    }
}
```
