---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-allCameras.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-allCameras.html"
source_sha256: 1e2994060708988557d34643131ee918cabea6fb5e0aa01282d1aab257ae966c
---

# [Camera](Camera.md).allCameras

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public static Camera[] allCameras;
```

### Description

Returns all enabled cameras in the Scene.

All cameras in the scene can be enabled or disabled. The [allCameras](Camera-allCameras.md)
value tells how many cameras are still enabled. If all the
cameras are disabled then a value of zero will be returned.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    private int count;

    void Start()
    {
        count = Camera.allCameras.Length;
        print("We've got " + count + " cameras");
    }
}
```
