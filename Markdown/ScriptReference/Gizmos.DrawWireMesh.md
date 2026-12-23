---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gizmos.DrawWireMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gizmos.DrawWireMesh.html"
source_sha256: e19e395291280e4a646b16df042dd35c0573d4a95add5fcd7217d80a8082a8bf
---

# [Gizmos](Gizmos.md).DrawWireMesh

## Declaration

```csharp
public static void DrawWireMesh(Mesh mesh,
Vector3 position = Vector3.zero,
Quaternion rotation = Quaternion.identity,
Vector3 scale = Vector3.one);
```

## Declaration

```csharp
public static void DrawWireMesh(Mesh mesh,
int submeshIndex,
Vector3 position = Vector3.zero,
Quaternion rotation = Quaternion.identity,
Vector3 scale = Vector3.one);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mesh | The [Mesh](Mesh.md) to draw the wireframe gizmo for. Mesh objects can be created and managed, or retrieved through the [MeshFilter](MeshFilter.md) component. |
| position | The mesh position in world space. The default position is zero. |
| rotation | Mesh orientation in world space. The default is identity quaternion. |
| scale | Mesh scale in world space. The default is a scale of 1. |
| submeshIndex | Submesh to draw (default is -1, which draws whole mesh). |

### Description

Draws a wireframe of a mesh at the specified transform.

The wire mesh gizmo is drawn with the currently set [Gizmos.color](Gizmos-color.md). Additional resources: [DrawMesh](Gizmos.DrawMesh.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    Mesh mesh = null;

    void OnDrawGizmosSelected()
    {
        // Draws a red wireframe of a Cube at the position of the object rotated by 45 degrees around the Y axis.
        if (mesh is null)
            mesh = Resources.GetBuiltinResource<Mesh>("Cube.fbx");
        Gizmos.color = Color.red;
        Gizmos.DrawWireMesh(mesh, transform.position, Quaternion.Euler(0f, 45f, 0f));
    }
}
```
