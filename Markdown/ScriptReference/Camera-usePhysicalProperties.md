---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-usePhysicalProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-usePhysicalProperties.html"
source_sha256: 1c3c46c68de2c75d51cb10ee2c7409f541719e42c8261e43e155385bdfe21a10
---

# [Camera](Camera.md).usePhysicalProperties

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public bool usePhysicalProperties;
```

### Description

Enable `usePhysicalProperties` to use physical camera properties to compute the field of view and the frustum.

The physical properties include the sensor size, lens shift, and focal length.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        Camera cam = gameObject.GetComponent<Camera>();
        cam.usePhysicalProperties = true;
        cam.focalLength = 60f;
    }

}
```
