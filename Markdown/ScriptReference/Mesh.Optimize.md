---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.Optimize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.Optimize.html"
source_sha256: 72ffa98186e7b9a3d9e6bd0d17847b3fcd9120346bc6f0fa35f075f3ae63ee2e
---

# [Mesh](Mesh.md).Optimize

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void Optimize();
```

### Description

Optimizes the Mesh data to improve rendering performance.

This function causes the geometry and vertices of the mesh to be reordered internally in an attempt to improve vertex cache utilisation on the graphics hardware and thus rendering performance. This operation can take a few seconds or more for complex meshes and should only be used where the ordering of the geometry and vertices is not significant as both will change.  
  
You should only use this function on meshes you generate procedurally in code, for regular mesh assets it is called automatically by the import pipeline when 'Optimize Mesh' is enabled in the mesh importer settings.  
  
This function is effectively the same as calling [OptimizeIndexBuffers](Mesh.OptimizeIndexBuffers.md) followed by [OptimizeReorderVertexBuffer](Mesh.OptimizeReorderVertexBuffer.md) on the mesh.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Mesh mesh = gameObject.GetComponent<MeshFilter>().mesh;
        mesh.Optimize();
    }
}
```
