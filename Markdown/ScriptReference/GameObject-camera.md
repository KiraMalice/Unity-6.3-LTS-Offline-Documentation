---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject-camera.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject-camera.html"
source_sha256: 9e8c0080c807316bbf984f738d22918344ea6294010987ba2e24bbc577dabdd9
---

**Removed**

# [GameObject](GameObject.md).camera

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
Obsolete 

public Component camera;
```

### Description

The [Camera](Camera.md) attached to this GameObject (Read Only). (Null if there is none attached).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Use GetComponent to access the camera
        Camera cam = gameObject.GetComponent<Camera>();
        cam.fieldOfView = 45;
    }
}
```
