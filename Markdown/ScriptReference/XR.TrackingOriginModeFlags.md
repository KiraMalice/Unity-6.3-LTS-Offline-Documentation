---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.TrackingOriginModeFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.TrackingOriginModeFlags.html"
source_sha256: 68e12263a3cb46502db5e5095e8f09d62a536ecf374e3e4a98ea652416c43d46
---

# TrackingOriginModeFlags

enumeration

## Declaration

```csharp

```

### Description

This enum provides context to where the 0,0,0 point of tracking for [InputDevice](XR.InputDevice.md)s is.

Each [XRInputSubsystem](XR.XRInputSubsystem.md) has a single origin for all reported [InputDevice](XR.InputDevice.md)s. The origin can be relative to either real-world objects, such as a physical tracking device, or virtual objects, such as the center of a user-drawn bounding region.

### Properties

| Property | Description |
| --- | --- |
| [Unknown](XR.TrackingOriginModeFlags.Unknown.md) | TrackingOriginModeFlags.Unknown enumerates when the XRInputSubsystem was not able to set its tracking origin or has no tracking. |
| [Device](XR.TrackingOriginModeFlags.Device.md) | XRInputSubsystem tracks all InputDevices in reference to the first known location of a specific InputDevice when set to TrackingOriginModeFlags.Device. |
| [Floor](XR.TrackingOriginModeFlags.Floor.md) | XRInputSubsystem tracks all InputDevices in reference to a point on the floor when set to TrackingOriginModeFlags.Floor. |
| [TrackingReference](XR.TrackingOriginModeFlags.TrackingReference.md) | XRInputSubsystem tracks all InputDevices in reference to an InputDevice with the InputDeviceCharacteristics.TrackingReference flag set when set to TrackingOriginModeFlags.TrackingReference. |
| [Unbounded](XR.TrackingOriginModeFlags.Unbounded.md) | XRInputSubsystem tracks all InputDevices in relation to a world anchor. This world anchor can change at any time, and is chosen by the runtime. |
