---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-allCamerasCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-allCamerasCount.html"
source_sha256: e0590a50a35b9b125b5a7f0d7d4ae164545108169a6649936510b792f90ec413
---

# [Camera](Camera.md).allCamerasCount

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public static int allCamerasCount;
```

### Description

The number of cameras in the current Scene.

Returns the size of the array that [Camera.allCameras](Camera-allCameras.md) returns and the amount of cameras that [Camera.GetAllCameras](Camera.GetAllCameras.md) will fill.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    private int count;

    void Start()
    {
        count = Camera.allCamerasCount;
        print("We've got " + count + " cameras");
    }
}
```
