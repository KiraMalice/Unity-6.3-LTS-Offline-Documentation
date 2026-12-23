---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Matrix4x4-identity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Matrix4x4-identity.html"
source_sha256: 2e3ed9fc92451ea479a985bf888d031c02d405b0798b688b8180f70b169aeefb
---

# [Matrix4x4](Matrix4x4.md).identity

## Declaration

```csharp
public static Matrix4x4 identity;
```

### Description

Returns the identity matrix (Read Only).

This is a matrix that effectively does nothing when applied.
It has 1s in the main diagonal and 0s in all other elements:

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        // will print:
        // 1.00000 0.00000 0.00000 0.00000
        // 0.00000 1.00000 0.00000 0.00000
        // 0.00000 0.00000 1.00000 0.00000
        // 0.00000 0.00000 0.00000 1.00000
        var matrix = Matrix4x4.identity;
        Debug.Log(matrix);
    }
}
```

Additional resources: [Matrix4x4.zero](Matrix4x4-zero.md), [isIdentity](Matrix4x4-isIdentity.md).
