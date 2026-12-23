---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RaycastHit-triangleIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RaycastHit-triangleIndex.html"
source_sha256: b87797c4db346fe7811bd8cce7f7a64bd267937b2f05c0809a2c225ad4b4d0ba
---

# [RaycastHit](RaycastHit.md).triangleIndex

## Declaration

```csharp
public int triangleIndex;
```

### Description

The index of the triangle that was hit.

Triangle index is only valid if the collider that was hit is a [MeshCollider](MeshCollider.md).

```csharp
// This script draws a debug line around mesh triangles
// as you move the mouse over them.
using UnityEngine;
using System.Collections;
using UnityEngine.InputSystem;

public class ExampleClass : MonoBehaviour
{
    Camera cam;

    void Start()
    {
        cam = GetComponent<Camera>();
    }

    void Update()
    {
        RaycastHit hit;
        if (!Physics.Raycast(cam.ScreenPointToRay(Mouse.current.position.ReadValue()), out hit))
            return;

        MeshCollider meshCollider = hit.collider as MeshCollider;
        if (meshCollider == null || meshCollider.sharedMesh == null)
            return;

        Mesh mesh = meshCollider.sharedMesh;
        Vector3[] vertices = mesh.vertices;
        int[] triangles = mesh.triangles;
        Vector3 p0 = vertices[triangles[hit.triangleIndex * 3 + 0]];
        Vector3 p1 = vertices[triangles[hit.triangleIndex * 3 + 1]];
        Vector3 p2 = vertices[triangles[hit.triangleIndex * 3 + 2]];
        Transform hitTransform = hit.collider.transform;
        p0 = hitTransform.TransformPoint(p0);
        p1 = hitTransform.TransformPoint(p1);
        p2 = hitTransform.TransformPoint(p2);
        Debug.DrawLine(p0, p1);
        Debug.DrawLine(p1, p2);
        Debug.DrawLine(p2, p0);
    }
}
```

Additional resources: [Physics.Raycast](Physics.Raycast.md), [Physics.Linecast](Physics.Linecast.md), [Physics.RaycastAll](Physics.RaycastAll.md).
