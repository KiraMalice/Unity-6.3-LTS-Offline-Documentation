---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystemDescriptor.GetMirrorBlitModeByIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystemDescriptor.GetMirrorBlitModeByIndex.html"
source_sha256: 2306545a324fe6d4bf80ff5c17c21da992e6bf8254f052111353be8bb167338e
---

# [XRDisplaySubsystemDescriptor](XR.XRDisplaySubsystemDescriptor.md).GetMirrorBlitModeByIndex

## Declaration

```csharp
public void GetMirrorBlitModeByIndex(int index,
out XR.XRMirrorViewBlitModeDesc mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mode | [XRMirrorViewBlitMode](XR.XRMirrorViewBlitMode.md) to populate. |
| index | Index of the mirror blit mode to get. |

### Description

Get a supported mirror view blit mode from the current display subsystem descriptor.
