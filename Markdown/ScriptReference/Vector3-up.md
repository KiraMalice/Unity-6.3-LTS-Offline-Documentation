---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3-up.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3-up.html"
source_sha256: 80ccc1adb7cf27f87dbcc51920ff912e3ae3bba83cd954cae283e80469e7d53d
---

# [Vector3](Vector3.md).up

## Declaration

```csharp
public static Vector3 up;
```

### Description

Shorthand for writing `Vector3(0, 1, 0)`.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        transform.position += Vector3.up * Time.deltaTime;
    }
}
```
