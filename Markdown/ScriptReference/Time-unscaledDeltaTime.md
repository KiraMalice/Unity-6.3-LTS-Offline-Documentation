---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-unscaledDeltaTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-unscaledDeltaTime.html"
source_sha256: 6358442b0c97f971c13d905124a1f5b51eea9b7348d922a6345481b0a5fe0012
---

# [Time](Time.md).unscaledDeltaTime

## Declaration

```csharp
public static float unscaledDeltaTime;
```

### Description

The timeScale-independent interval in seconds from the last frame to the current one (Read Only).

When called from inside MonoBehaviour's [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md), it returns the unscaled fixed framerate
delta time.  
  
Unlike [Time.deltaTime](Time-deltaTime.md) this value is not affected by [Time.timeScale](Time-timeScale.md).  
  
See [Time and Frame Rate Management](../Manual/managing-time-and-frame-rate.md) in the User Manual for more information about how this property relates to the other Time properties.  
  
**Note**: On Android platforms, Time.unscaledDeltaTime may return very small values on the first frame after the application resumes from a paused or unfocused state. This can occur when very little real time has elapsed between frames.
This behavior is expected and transient. Scripts should account for this when relying on Time.unscaledDeltaTime.
