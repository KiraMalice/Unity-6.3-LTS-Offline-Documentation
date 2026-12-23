---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.AddGraphicsThreadMirrorViewBlit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.AddGraphicsThreadMirrorViewBlit.html"
source_sha256: a656e344271ca26d444ec9ec9f34e3db124d7813731e5e9916e610118337c7f6
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).AddGraphicsThreadMirrorViewBlit

## Declaration

```csharp
Obsolete 


public bool AddGraphicsThreadMirrorViewBlit(Rendering.CommandBuffer cmd,
bool allowGraphicsStateInvalidate);
```

## Declaration

```csharp
public bool AddGraphicsThreadMirrorViewBlit(Rendering.CommandBuffer cmd,
bool allowGraphicsStateInvalidate,
int mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cmd | The target [CommandBuffer](Rendering.CommandBuffer.md) that records the native blit event. |
| allowGraphicsStateInvalidate | True causes the graphics device to invalidate internal states before and after calling into the provider's native blit. This ensures the GFX internal states' consistency with the cost of some runtime performance. |
| mode | The [XRMirrorViewBlitMode](XR.XRMirrorViewBlitMode.md) XR display should perform. |

### Returns

**bool**
Returns true if native blit event is successfully recorded. Returns false otherwise.

### Description

This function records the display subsystem's native blit event to the target command buffer. This function is typically called by a scriptable rendering pipeline.
