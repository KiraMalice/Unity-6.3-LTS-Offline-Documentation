---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.DrawingScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.DrawingScope.html"
source_sha256: 00de896df56aec3c060c0a65cca7a8625f2d01de4ff0c9a534e962b9355589d4
---

# DrawingScope

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Disposable helper struct for automatically setting and reverting [Handles.color](Handles-color.md) and/or [Handles.matrix](Handles-matrix.md).

This struct allows you to temporarily set the value of [Handles.color](Handles-color.md) and/or [Handles.matrix](Handles-matrix.md) inside of a block of code and automatically revert them to their previous values when the scope is exited.

```csharp
using UnityEditor;
using UnityEngine;

// a custom editor that draws a labeled circle around the selected MeshRenderer in the scene view
[CustomEditor(typeof(MeshRenderer))]
public class MeshRendererEditor : Editor
{
    protected virtual void OnSceneGUI()
    {
        MeshRenderer meshRenderer = (MeshRenderer)target;

        // get an orientation pointing from the selected object to the camera
        Vector3 cameraToTarget = Camera.current.transform.position - meshRenderer.transform.position;
        Quaternion billboardOrientation = Quaternion.LookRotation(cameraToTarget, Camera.current.transform.up);

        // set the handle matrix to the target's position, oriented facing the camera
        Matrix4x4 matrix = Matrix4x4.TRS(meshRenderer.transform.position, billboardOrientation, Vector3.one);
        using (new Handles.DrawingScope(Color.magenta, matrix))
        {
            // draw a magenta circle around the selected object with a label at the top
            Vector3 size = meshRenderer.bounds.size;
            float radius = Mathf.Max(size.x, size.y, size.z);
            Handles.DrawWireArc(Vector3.zero, Vector3.forward, Vector3.right, 360f, radius);
            Handles.Label(Vector3.up * radius, meshRenderer.name);
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [originalColor](Handles.DrawingScope-originalColor.md) | The value of Handles.color at the time this DrawingScope was created. |
| [originalMatrix](Handles.DrawingScope-originalMatrix.md) | The value of Handles.matrix at the time this DrawingScope was created. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Handles.DrawingScope](Handles.DrawingScope-ctor.md) | Create a new DrawingScope and set Handles.color and/or Handles.matrix to the specified values. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Handles.DrawingScope.Dispose.md) | Automatically reverts Handles.color and Handles.matrix to their values prior to entering the scope, when the scope is exited. You do not need to call this method manually. |
