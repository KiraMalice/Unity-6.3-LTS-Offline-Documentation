---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Display.SetRenderingResolution.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Display.SetRenderingResolution.html"
source_sha256: c55d2b704edbeaf7b25588c5110dd77f5e01cc45f0be34feda68597002e01491
---

# [Display](Display.md).SetRenderingResolution

## Declaration

```csharp
public void SetRenderingResolution(int w,
int h);
```

### Parameters

| Parameter | Description |
| --- | --- |
| w | The rendering width in pixels. |
| h | The rendering height in pixels. |

### Description

Sets rendering resolution for the display.

This method is only supported on Android and iOS platforms. On Windows platforms, you can use [Display.Activate](Display.Activate.md) or [Display.SetParams](Display.SetParams.md) instead.  
  
 You can set the rendering resolution as different to the native display resolution. Refer to [systemWidth](Display-systemWidth.md) and [systemHeight](Display-systemHeight.md).
