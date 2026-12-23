---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.InputTracking-disablePositionalTracking.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.InputTracking-disablePositionalTracking.html"
source_sha256: ce95845ea0ac68c04f835ca0536c3b419ea096e9f2e2c5d9b0d86bc4fbf1d64e
---

**Method group is Obsolete**

# [InputTracking](XR.InputTracking.md).disablePositionalTracking

## Declaration

```csharp
Obsolete 

public static bool disablePositionalTracking;
```

### Description

Disables positional tracking in XR. This takes effect the next time the head pose is sampled. If set to true the camera only tracks headset rotation state.

This will disable the neck model in seated XR experiences. The only positional component remaining is the space between the eyes.  
  
This functionality is most useful for 360 video use case where you don't want to allow the head to translate at all.
