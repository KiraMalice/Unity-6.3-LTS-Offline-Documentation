---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystemDescriptor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystemDescriptor.html"
source_sha256: 9aa8b4d71a35ebebcf80f5a7036429df189a940aebcd6f97ad21cecc814162e4
---

# XRDisplaySubsystemDescriptor

class in
UnityEngine.XR

/

Inherits from:[IntegratedSubsystemDescriptor](IntegratedSubsystemDescriptor.md)

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

Class providing information about [XRDisplaySubsystem](XR.XRDisplaySubsystem.md) registration.

### Properties

| Property | Description |
| --- | --- |
| [disablesLegacyVr](XR.XRDisplaySubsystemDescriptor-disablesLegacyVr.md) | Indicates whether legacy VR settings must be disabled for the subsystem. Set to true if the Editor must disable the legacy VR settings disabled; otherwise false. |
| [enableBackBufferMSAA](XR.XRDisplaySubsystemDescriptor-enableBackBufferMSAA.md) | Indicates whether MSAA must be resolved in the back buffer. Set to true if MSAA needs to be resolved in the back buffer; otherwise false. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetAvailableMirrorBlitModeCount](XR.XRDisplaySubsystemDescriptor.GetAvailableMirrorBlitModeCount.md) | Get current display subsystem's total number of supported mirror blit modes. |
| [GetMirrorBlitModeByIndex](XR.XRDisplaySubsystemDescriptor.GetMirrorBlitModeByIndex.md) | Get a supported mirror view blit mode from the current display subsystem descriptor. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [id](IntegratedSubsystemDescriptor-id.md) | A unique string that identifies the subsystem that this Descriptor can create. |
