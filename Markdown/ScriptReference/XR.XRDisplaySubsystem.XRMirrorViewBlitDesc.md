---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.XRMirrorViewBlitDesc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.XRMirrorViewBlitDesc.html"
source_sha256: 98c3b22c4f2f2a511bed4553305e1846fcf4272d8ac94f1e9bd6c7eb471e3cde
---

# XRMirrorViewBlitDesc

struct in
UnityEngine.XR

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

All information in this struct describes the desired mirror view blit operation.

And XRMirrorViewBlitDesc can contain more than one [XRBlitParams](XR.XRDisplaySubsystem.XRBlitParams.md) (describes exactly one blit operation). The render pipeline can query each child [XRBlitParams](XR.XRDisplaySubsystem.XRBlitParams.md) via GetBlitParameter. [XRMirrorViewBlitDesc](XR.XRDisplaySubsystem.XRMirrorViewBlitDesc.md) is typically consumed by a scriptable rendering pipeline.

### Properties

| Property | Description |
| --- | --- |
| [blitParamsCount](XR.XRDisplaySubsystem.XRMirrorViewBlitDesc-blitParamsCount.md) | The number of XRBlitParams entries for this XRMirrorViewBlitDesc. |
| [nativeBlitAvailable](XR.XRDisplaySubsystem.XRMirrorViewBlitDesc-nativeBlitAvailable.md) | When this is true, the current display subsystem supports native blit and AddGraphicsThreadMirrorViewBlit must be called to perform native blit. |
| [nativeBlitInvalidStates](XR.XRDisplaySubsystem.XRMirrorViewBlitDesc-nativeBlitInvalidStates.md) | When this is true, display subsystem will modifiy the graphics state. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetBlitParameter](XR.XRDisplaySubsystem.XRMirrorViewBlitDesc.GetBlitParameter.md) | Gets an XRBlitParams for a specific XRMirrorViewBlitDesc. |
