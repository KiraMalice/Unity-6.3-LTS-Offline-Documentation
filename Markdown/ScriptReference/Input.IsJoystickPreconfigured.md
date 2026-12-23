---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input.IsJoystickPreconfigured.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input.IsJoystickPreconfigured.html"
source_sha256: 5d489cf1a9f98232e4c0411f2915deba099213164173228e2383af985c918e27
---

# [Input](Input.md).IsJoystickPreconfigured

## Declaration

```csharp
public static bool IsJoystickPreconfigured(string joystickName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| joystickName | The name of the joystick to check (returned by [Input.GetJoystickNames](Input.GetJoystickNames.md)). |

### Returns

**bool**
True if the joystick layout has been preconfigured; false otherwise.

### Description

Determine whether a particular joystick model has been preconfigured by Unity. (Linux-only).

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
Preconfigured joysticks report indices for buttons and axes in the following order.
Buttons: A, B, X, Y, left bumper, right bumper, select, start, guide, left stick press, right stick press
Axes: left stick x, left stick y, left trigger, right stick x, right stick y, right trigger, dpad horizontal, dpad vertical.
