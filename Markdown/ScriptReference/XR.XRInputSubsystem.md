---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRInputSubsystem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRInputSubsystem.html"
source_sha256: 3a43937d5a33ff2702193d2836b1ef8154628a185545c96714fc4b0d18c29ade
---

# XRInputSubsystem

class in
UnityEngine.XR

/

Inherits from:[IntegratedSubsystem](IntegratedSubsystem.md)

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

XRInputSubsystem
Instance is used to enable and disable the inputs coming from a specific plugin.

Starting up an XRInputSubsystem
Instance will cause that plugin to start feeding input device data to the following [InputTracking](XR.InputTracking.md) systems: XR.InputTracking.GetLocalPosition and XR.InputTracking.GetLocalRotation. Calling the Stop or Shutdown functions will disable polling any input device data for that plugin.

### Public Methods

| Method | Description |
| --- | --- |
| [GetSupportedTrackingOriginModes](XR.XRInputSubsystem.GetSupportedTrackingOriginModes.md) | Gets all TrackingOriginModeFlags that this subsystem supports. |
| [GetTrackingOriginMode](XR.XRInputSubsystem.GetTrackingOriginMode.md) | Gets the Tracking Origin Mode. |
| [TryGetBoundaryPoints](XR.XRInputSubsystem.TryGetBoundaryPoints.md) | Gets the list of 3D position values that represents the SDK-set boundary. |
| [TryGetInputDevices](XR.XRInputSubsystem.TryGetInputDevices.md) | Gets a list of all connected InputDevices reported by this XRInputSubsystem. |
| [TryRecenter](XR.XRInputSubsystem.TryRecenter.md) | Centers the tracking features on all InputDevices to the current position and orientation of the head-mounted device. |
| [TrySetTrackingOriginMode](XR.XRInputSubsystem.TrySetTrackingOriginMode.md) | Attempts to set the TrackingOriginModeFlags of the subsystem. |

### Events

| Event | Description |
| --- | --- |
| [boundaryChanged](XR.XRInputSubsystem-boundaryChanged.md) | An event that takes the delegate instance that the XRInputSubsystem calls when it changes its tracking boundary. |
| [trackingOriginUpdated](XR.XRInputSubsystem-trackingOriginUpdated.md) | An event that takes the delegate instance that the XRInputSubsystem calls when it changes the origin it reports devices at. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [running](IntegratedSubsystem-running.md) | Whether or not the subsystem is running. |

### Public Methods

| Method | Description |
| --- | --- |
| [Destroy](IntegratedSubsystem.Destroy.md) | Destroys this instance of a subsystem. |
| [Start](IntegratedSubsystem.Start.md) | Starts an instance of a subsystem. |
| [Stop](IntegratedSubsystem.Stop.md) | Stops an instance of a subsystem. |
