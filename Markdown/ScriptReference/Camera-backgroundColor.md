---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-backgroundColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-backgroundColor.html"
source_sha256: 905c290df0c689cca61755d7f509719238992e8bc3437571f71543aa654e93df
---

# [Camera](Camera.md).backgroundColor

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Color backgroundColor;
```

### Description

The color with which the screen will be cleared.

Only used if [clearFlags](Camera-clearFlags.md) are set to [CameraClearFlags.SolidColor](CameraClearFlags.SolidColor.md) (or [CameraClearFlags.Skybox](CameraClearFlags.Skybox.md) but the skybox is not set up).

```csharp
// ping-pong animate background color
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Color color1 = Color.red;
    public Color color2 = Color.blue;
    public float duration = 3.0F;

    public Camera cam;

    void Start()
    {
        cam = GetComponent<Camera>();
        cam.clearFlags = CameraClearFlags.SolidColor;
    }

    void Update()
    {
        float t = Mathf.PingPong(Time.time, duration) / duration;
        cam.backgroundColor = Color.Lerp(color1, color2, t);
    }
}
```

Additional resources: [camera component](../Manual/class-Camera.md), [Camera.clearFlags](Camera-clearFlags.md)
