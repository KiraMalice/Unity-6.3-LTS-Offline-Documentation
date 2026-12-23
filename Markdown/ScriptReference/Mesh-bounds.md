---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh-bounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh-bounds.html"
source_sha256: 6fe37046d550408c9dc228b9885dac0a77692e280c173ce91c908d8097001340
---

# [Mesh](Mesh.md).bounds

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public Bounds bounds;
```

### Description

The bounding volume of the mesh that contain all vertices of the mesh.

This is the axis-aligned bounding box of the mesh in its own space, so the bounds don't change if you change the Transform position, rotation or scale. The [Renderer.bounds](Renderer-bounds.md) property is similar but returns the bounds in world space.

```csharp
// Generates planar UV coordinates independent of mesh size
// by scaling vertices by the bounding box size

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Mesh mesh = GetComponent<MeshFilter>().mesh;
        Vector3[] vertices = mesh.vertices;
        Vector2[] uvs = new Vector2[vertices.Length];
        Bounds bounds = mesh.bounds;
        int i = 0;
        while (i < uvs.Length)
        {
            uvs[i] = new Vector2(vertices[i].x / bounds.size.x, vertices[i].z / bounds.size.x);
            i++;
        }
        mesh.uv = uvs;
    }
}
```
