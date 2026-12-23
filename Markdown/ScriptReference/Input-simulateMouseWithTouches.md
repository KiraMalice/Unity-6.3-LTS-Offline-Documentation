---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-simulateMouseWithTouches.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-simulateMouseWithTouches.html"
source_sha256: b26d3115c910f2265a57f227e3091872b4e6bda8c6b65121b963d8596dc84ee0
---

# [Input](Input.md).simulateMouseWithTouches

## Declaration

```csharp
public static bool simulateMouseWithTouches;
```

### Description

Enables/Disables mouse simulation with touches. By default this option is enabled.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
If enabled, up to three concurrent touches are translated to state on the respective mouse buttons (example: a two-finger tap will be equal to a right-button mouse click).
