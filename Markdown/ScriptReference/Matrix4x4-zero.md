---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Matrix4x4-zero.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Matrix4x4-zero.html"
source_sha256: f7f4c1c6d441137190b8378ece14a2f703d8ca5a6f3deacfc72709c6e93be4bd
---

# [Matrix4x4](Matrix4x4.md).zero

## Declaration

```csharp
public static Matrix4x4 zero;
```

### Description

Returns a matrix with all elements set to zero (Read Only).

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        // will print:
        // 0.00000 0.00000 0.00000 0.00000
        // 0.00000 0.00000 0.00000 0.00000
        // 0.00000 0.00000 0.00000 0.00000
        // 0.00000 0.00000 0.00000 0.00000
        var matrix = Matrix4x4.zero;
        Debug.Log(matrix);
    }
}
```

Additional resources: [Matrix4x4.identity](Matrix4x4-identity.md) property.
