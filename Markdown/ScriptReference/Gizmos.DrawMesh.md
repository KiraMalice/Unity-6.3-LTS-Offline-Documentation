---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gizmos.DrawMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gizmos.DrawMesh.html"
source_sha256: eabdc44b61f794c339ea406fd42c83fc7cb7801da97738ed6f78c61e0687cd14
---

# [Gizmos](Gizmos.md).DrawMesh

## Declaration

```csharp
public static void DrawMesh(Mesh mesh,
Vector3 position = Vector3.zero,
Quaternion rotation = Quaternion.identity,
Vector3 scale = Vector3.one);
```

## Declaration

```csharp
public static void DrawMesh(Mesh mesh,
int submeshIndex,
Vector3 position = Vector3.zero,
Quaternion rotation = Quaternion.identity,
Vector3 scale = Vector3.one);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mesh | The [Mesh](Mesh.md) to draw as a gizmo. Mesh objects can be created and managed, or retrieved through the [MeshFilter](MeshFilter.md) component. |
| position | The mesh position in world space. The default position is zero. |
| rotation | The mesh orientation in world space. The default is identity quaternion. |
| scale | Mesh scale in world space (default is scale of 1). |
| submeshIndex | The submesh to draw. The default is -1, which draws the whole mesh. |

### Description

Draws a mesh gizmo at the specified transform.

The mesh gizmo is drawn with the currently set [Gizmos.color](Gizmos-color.md). Additional resources: [DrawWireMesh](Gizmos.DrawWireMesh.md).

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    Mesh mesh = null;

    void OnDrawGizmosSelected()
    {
        // Draws a yellow Cube at the position of the object rotated by 45 degrees around the Y axis.
        if (mesh is null)
            mesh = Resources.GetBuiltinResource<Mesh>("Cube.fbx");
        Gizmos.color = Color.yellow;
        Gizmos.DrawMesh(mesh, transform.position, Quaternion.Euler(0f, 45f, 0f));
    }
}
```
