---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics-bounceThreshold.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics-bounceThreshold.html"
source_sha256: 9305e50b643dffdfadde8c96714b007d2ac57c2488ec2273569bc6a61b145a9d
---

# [Physics](Physics.md).bounceThreshold

## Declaration

```csharp
public static float bounceThreshold;
```

### Description

Two colliding objects with a relative velocity below this will not bounce (default 2). Must be positive.

This value is usually changed in `Edit->Project Settings->Physics` inspector instead of from scripts.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Physics.bounceThreshold = 1;
    }
}
```
