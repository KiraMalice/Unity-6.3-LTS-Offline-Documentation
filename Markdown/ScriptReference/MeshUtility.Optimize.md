---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshUtility.Optimize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshUtility.Optimize.html"
source_sha256: fd5c0d8ed25ae0d50a49447e49d7951f19116527957f450edf6bafd91165ad8f
---

# [MeshUtility](MeshUtility.md).Optimize

## Declaration

```csharp
public static void Optimize(Mesh mesh);
```

### Description

Optimizes the Mesh data to improve rendering performance.

This function causes the geometry and vertices of the mesh to be reordered internally in an attempt to improve vertex cache utilisation on the graphics hardware and thus rendering performance. This operation can take a few seconds or more for complex meshes and should only be used where the ordering of the geometry and vertices is not significant as both will change.  
  
You should only use this function on meshes you generate procedurally in code, for regular mesh assets it is called automatically by the import pipeline when 'Optimize Mesh' is enabled in the mesh importer settings.  
  
This function is effectively the same as calling [Mesh.Optimize](Mesh.Optimize.md) or [Mesh.OptimizeIndexBuffers](Mesh.OptimizeIndexBuffers.md) followed by [Mesh.OptimizeReorderVertexBuffer](Mesh.OptimizeReorderVertexBuffer.md) on the mesh.

```csharp
using UnityEngine;
using UnityEditor;

public class Example : MonoBehaviour
{
    void Start()
    {
        Mesh mesh = gameObject.GetComponent<MeshFilter>().mesh;
        MeshUtility.Optimize(mesh);
    }
}
```
