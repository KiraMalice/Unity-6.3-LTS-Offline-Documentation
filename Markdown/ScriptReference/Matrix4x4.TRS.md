---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Matrix4x4.TRS.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Matrix4x4.TRS.html"
source_sha256: 9b20cb854ce1641bddaec77bcd46ac661715b39af15a368dd5912112abccdc7c
---

# [Matrix4x4](Matrix4x4.md).TRS

## Declaration

```csharp
public static Matrix4x4 TRS(Vector3 pos,
Quaternion q,
Vector3 s);
```

### Description

Creates a translation, rotation and scaling matrix.

The returned matrix is such that it places objects at position `pos`,
oriented in rotation `q` and scaled by `s`.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    // Translate, rotate and scale a mesh. Try altering
    // the parameters in the inspector while running
    // to see the effect they have.

    public Vector3 translation;
    public Vector3 eulerAngles;
    public Vector3 scale = new Vector3(1, 1, 1);


    MeshFilter mf;
    Vector3[] origVerts;
    Vector3[] newVerts;


    void Start()
    {
        // Get the Mesh Filter component, save its original vertices
        // and make a new vertex array for processing.
        mf = GetComponent<MeshFilter> ();
        origVerts = mf.mesh.vertices;
        newVerts = new Vector3[origVerts.Length];
    }


    void Update()
    {
        // Set a Quaternion from the specified Euler angles.
        Quaternion rotation = Quaternion.Euler(eulerAngles.x, eulerAngles.y, eulerAngles.z);

        // Set the translation, rotation and scale parameters.
        Matrix4x4 m = Matrix4x4.TRS(translation, rotation, scale);

        // For each vertex...
        for (int i = 0; i < origVerts.Length; i++)
        {
            // Apply the matrix to the vertex.
            newVerts[i] = m.MultiplyPoint3x4(origVerts[i]);
        }

        // Copy the transformed vertices back to the mesh.
        mf.mesh.vertices = newVerts;
    }
}
```

Additional resources: [TRS](Matrix4x4.TRS.md), [Rotate](Matrix4x4.Rotate.md), [Scale](Matrix4x4.Scale.md), [Translate](Matrix4x4.Translate.md), [SetTRS](Matrix4x4.SetTRS.md) functions.
