---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/tvOS.Device-advertisingIdentifier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/tvOS.Device-advertisingIdentifier.html"
source_sha256: 0113198a689c4378ad91936befb579592953d42eeb6756a33223c6a6662d3ae2
---

# [Device](tvOS.Device.md).advertisingIdentifier

## Declaration

```csharp
public static string advertisingIdentifier;
```

### Description

The device advertising ID (IDFA) for ad attribution and analytics.

A UUID that identifies the device for advertising. This is the same as Apple's `ASIdentifierManager.advertisingIdentifier`. Use of this property may require extra App Store steps for advertising and privacy. If the user has limited ad tracking (use [Device.advertisingTrackingEnabled](tvOS.Device-advertisingTrackingEnabled.md) to check), the ID may be zeroed or restricted. You must not use the ID for cross-app tracking when it is zeroed or restricted.  
  
For an async option that also returns tracking status, use [Application.RequestAdvertisingIdentifierAsync](Application.RequestAdvertisingIdentifierAsync.md).
