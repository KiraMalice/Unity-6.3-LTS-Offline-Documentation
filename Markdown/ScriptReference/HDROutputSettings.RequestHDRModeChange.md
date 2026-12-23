---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HDROutputSettings.RequestHDRModeChange.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HDROutputSettings.RequestHDRModeChange.html"
source_sha256: cdadd8355c6a96424492233e9389882b1c451d29e8ed283d0d1994552283bc71
---

# [HDROutputSettings](HDROutputSettings.md).RequestHDRModeChange

## Declaration

```csharp
public void RequestHDRModeChange(bool enabled);
```

### Parameters

| Parameter | Description |
| --- | --- |
| enabled | Indicates whether HDR should be enabled. |

### Description

Use this function to request a change in the HDR Output Mode and in the value of [HDROutputSettings.active](HDROutputSettings-active.md).

When calling this function, Unity automatically sets the [HDROutputSettings.HDRModeChangeRequested](HDROutputSettings.HDRModeChangeRequested.md) property to `true` until the HDR Output Mode change completes.  
  
This functionality could be used to implement an in application menu allowing users to swap in or our of HDR display mode.  
  
Some platforms cannot swap in or out of HDR display mode at runtime. See [SystemInfo.hdrDisplaySupportFlags](SystemInfo-hdrDisplaySupportFlags.md) for more information.  
  
Accessing this member results in an exception if HDR is not available on the display. Use [HDROutputSettings.available](HDROutputSettings-available.md) for the display to check that HDR is available.
