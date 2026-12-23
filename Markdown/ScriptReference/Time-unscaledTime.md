---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-unscaledTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-unscaledTime.html"
source_sha256: ab8f5978d2e049d441bfff18c3890e5faf4c5983eddfde53559bfc383a34d1de
---

# [Time](Time.md).unscaledTime

## Declaration

```csharp
public static float unscaledTime;
```

### Description

The timeScale-independent time for this frame (Read Only). This is the time in seconds since the start of the game.

When called from inside MonoBehaviour's [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md), it returns [Time.fixedUnscaledTime](Time-fixedUnscaledTime.md).  
  
 Unlike [Time.realtimeSinceStartup](Time-realtimeSinceStartup.md), this returns the same value if called multiple times in a single frame and when the Editor is paused.
Unlike [Time.time](Time-time.md) this value is not affected by [Time.timeScale](Time-timeScale.md) and [Time.maximumDeltaTime](Time-maximumDeltaTime.md).  
  
See [Time and Frame Rate Management](../Manual/managing-time-and-frame-rate.md) in the User Manual for more information about how this property relates to the other Time properties.
