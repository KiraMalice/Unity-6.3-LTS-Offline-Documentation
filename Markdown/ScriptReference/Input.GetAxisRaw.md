---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input.GetAxisRaw.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input.GetAxisRaw.html"
source_sha256: 413c462b2ca77914b1c2d029c1ce10775c9280cc526b6130c01064b8e5edd537
---

# [Input](Input.md).GetAxisRaw

## Declaration

```csharp
public static float GetAxisRaw(string axisName);
```

### Description

Returns the value of the virtual axis identified by `axisName` with no smoothing filtering applied.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
The value will be in the range -1...1 for keyboard and joystick input.
Since input is not smoothed, keyboard input will always be either -1, 0 or 1.
This is useful if you want to do all smoothing of keyboard input processing yourself.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Update()
    {
        float speed = Input.GetAxisRaw("Horizontal") * Time.deltaTime;
        transform.Rotate(0, speed, 0);
    }
}
```

The [GetAxis](Input.GetAxis.md) page describes in detail what the `axisName` for [GetAxisRaw](Input.GetAxisRaw.md) means. For example the `Horizontal` axis is managed by `Left` and `Right`, and `a` and `d` keys. Other Input Axes can be seen in the `Edit->Settings->Input` window.
