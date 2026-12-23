---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-targetDisplay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-targetDisplay.html"
source_sha256: 8c277c84d0ea7976014275ae2dc2917f01a10cf56da4308ca91691d92d028c6a
---

# [Camera](Camera.md).targetDisplay

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public int targetDisplay;
```

### Description

Set the target display for this Camera.

This setting makes a Camera render into the specified display.
Maximum number of displays (eg. monitors) supported is 8.  
  
This property has no effect on **Android** and **iOS** platforms, consider using [Camera.SetTargetBuffers](Camera.SetTargetBuffers.md).  
  
Additional resources: [Display](Display.md) class, [Canvas.targetDisplay](Canvas-targetDisplay.md).
