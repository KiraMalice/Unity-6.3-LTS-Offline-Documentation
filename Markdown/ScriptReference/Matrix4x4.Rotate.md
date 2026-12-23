---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Matrix4x4.Rotate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Matrix4x4.Rotate.html"
source_sha256: b724e8f110b8210d7cd644a5d37e73bb2aefd8bbbd2eb09ed2351b2bece2e59b
---

# [Matrix4x4](Matrix4x4.md).Rotate

## Declaration

```csharp
public static Matrix4x4 Rotate(Quaternion q);
```

### Description

Creates a rotation matrix.

```csharp
// Translate, rotate and scale a mesh. Try varying
    // the parameters in the inspector while running
    // to see the effect they have.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour {
    public Vector3 eulerAngles;
    private MeshFilter mf;
    private Vector3[] origVerts;
    private Vector3[] newVerts;

    void Start() {
        mf = GetComponent<MeshFilter>();
        origVerts = mf.mesh.vertices;
        newVerts = new Vector3[origVerts.Length];
    }

    void Update() {
        Quaternion rotation = Quaternion.Euler(eulerAngles.x, eulerAngles.y, eulerAngles.z);
        Matrix4x4 m = Matrix4x4.Rotate(rotation);
        int i = 0;
        while (i < origVerts.Length) {
            newVerts[i] = m.MultiplyPoint3x4(origVerts[i]);
            i++;
        }
        mf.mesh.vertices = newVerts;
    }
}
```

Additional resources: [TRS](Matrix4x4.TRS.md), [Scale](Matrix4x4.Scale.md), [Translate](Matrix4x4.Translate.md), [SetTRS](Matrix4x4.SetTRS.md) functions.
