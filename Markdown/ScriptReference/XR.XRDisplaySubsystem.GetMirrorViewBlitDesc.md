---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.GetMirrorViewBlitDesc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.GetMirrorViewBlitDesc.html"
source_sha256: 80ba421236190f9cc20d636b2a2aaff60e2705f3d4eaa0d0db68e39b6f2cd706
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).GetMirrorViewBlitDesc

## Declaration

```csharp
Obsolete 


public bool GetMirrorViewBlitDesc(RenderTexture mirrorRt,
out XR.XRDisplaySubsystem.XRMirrorViewBlitDesc outDesc);
```

## Declaration

```csharp
public bool GetMirrorViewBlitDesc(RenderTexture mirrorRt,
out XR.XRDisplaySubsystem.XRMirrorViewBlitDesc outDesc,
int mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mirrorRt | A render texture representing mirror view's render target. |
| outDesc | Information that describes desired mirror view blit operation. |
| mode | The [XRMirrorViewBlitMode](XR.XRMirrorViewBlitMode.md) XR display should perform. |

### Returns

**bool**
Return true if information is retrieved successfully, false otherwise.

### Description

Get a mirror view blit operation descriptor from the current display subsystem.
