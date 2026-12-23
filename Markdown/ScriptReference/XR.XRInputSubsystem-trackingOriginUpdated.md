---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRInputSubsystem-trackingOriginUpdated.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRInputSubsystem-trackingOriginUpdated.html"
source_sha256: 079b8c0979b7ab910b0218673594f8af3f9c152162ebc96b665b1c2302930201
---

# [XRInputSubsystem](XR.XRInputSubsystem.md).trackingOriginUpdated

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Unity calls this delegate when the TrackingOriginFlags changes. |

### Description

An event that takes the delegate instance that the [XRInputSubsystem](XR.XRInputSubsystem.md) calls when it changes the origin it reports devices at.

This can be due to a change in the TrackingOriginFlags or from the [XRInputSubsystem](XR.XRInputSubsystem.md) moving the location of the origin without changing the type. See XRInputSubsystem.GetTrackingOrigin in order to see the new TrackingOriginFlags.
