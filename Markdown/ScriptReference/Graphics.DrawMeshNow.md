---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Graphics.DrawMeshNow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Graphics.DrawMeshNow.html"
source_sha256: 23d66be40ee95611f1b9b0a276494f589146d6afcdaf17102e3eb085ad69af41
---

# [Graphics](Graphics.md).DrawMeshNow

## Declaration

```csharp
public static void DrawMeshNow(Mesh mesh,
Vector3 position,
Quaternion rotation);
```

## Declaration

```csharp
public static void DrawMeshNow(Mesh mesh,
Vector3 position,
Quaternion rotation,
int materialIndex);
```

## Declaration

```csharp
public static void DrawMeshNow(Mesh mesh,
Matrix4x4 matrix);
```

## Declaration

```csharp
public static void DrawMeshNow(Mesh mesh,
Matrix4x4 matrix,
int materialIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mesh | The [Mesh](Mesh.md) to draw. |
| position | Position of the mesh. |
| rotation | Rotation of the mesh. |
| matrix | The transformation matrix of the mesh (combines position, rotation and other transformations). |
| materialIndex | Subset of the mesh to draw. |

### Description

Draw a mesh immediately.

This function will draw a given mesh immediately. Currently set shader and
material (see [Material.SetPass](Material.SetPass.md)) will be used.  
  
The mesh will be just drawn once,
it won't be per-pixel lit and will not cast or receive real-time shadows. If you want
full integration with lighting and shadowing, use [Graphics.DrawMesh](Graphics.DrawMesh.md) instead.

```csharp
using UnityEngine;
using System.Collections;

// Attach this script to a Camera
public class ExampleClass : MonoBehaviour {
    public Mesh mesh;
    public Material mat;
    public void OnPostRender() {
        // set first shader pass of the material
        mat.SetPass(0);
        // draw mesh at the origin
        Graphics.DrawMeshNow(mesh, Vector3.zero, Quaternion.identity);
    }
}
```

Additional resources: [Graphics.DrawMesh](Graphics.DrawMesh.md), [Material.SetPass](Material.SetPass.md).
