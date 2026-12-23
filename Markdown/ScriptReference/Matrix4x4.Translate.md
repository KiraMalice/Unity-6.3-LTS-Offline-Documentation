---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Matrix4x4.Translate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Matrix4x4.Translate.html"
source_sha256: d42bd65d13aeb9081c713001b02f380e26165036cdf6956e1cd89a48ebbb2737
---

# [Matrix4x4](Matrix4x4.md).Translate

## Declaration

```csharp
public static Matrix4x4 Translate(Vector3 vector);
```

### Description

Creates a translation matrix.

```csharp
// Translate, rotate and scale a mesh. Try varying
// the parameters in the inspector while running
// to see the effect they have.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour {
    public Vector3 translation;
    private MeshFilter mf;
    private Vector3[] origVerts;
    private Vector3[] newVerts;

    void Start() {
        mf = GetComponent<MeshFilter>();
        origVerts = mf.mesh.vertices;
        newVerts = new Vector3[origVerts.Length];
    }

    void Update() {
        Matrix4x4 m = Matrix4x4.Translate(translation);
        int i = 0;
        while (i < origVerts.Length) {
            newVerts[i] = m.MultiplyPoint3x4(origVerts[i]);
            i++;
        }
        mf.mesh.vertices = newVerts;
    }
}
```

Additional resources: [TRS](Matrix4x4.TRS.md), [Rotate](Matrix4x4.Rotate.md), [Scale](Matrix4x4.Scale.md), [SetTRS](Matrix4x4.SetTRS.md) functions.
