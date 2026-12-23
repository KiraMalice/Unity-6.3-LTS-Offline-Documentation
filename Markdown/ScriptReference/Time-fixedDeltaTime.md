---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-fixedDeltaTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-fixedDeltaTime.html"
source_sha256: 8bbb7e13cfe60261eb413eeae5468fec076a9dd0dacb90ff12e947ca67ecbcf4
---

# [Time](Time.md).fixedDeltaTime

## Declaration

```csharp
public static float fixedDeltaTime;
```

### Description

The interval in seconds of in-game time at which physics and other fixed frame rate updates (like MonoBehaviour's [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md)) are performed.

The `fixedDeltaTime` interval is always relative to the in-game time which [Time.timeScale](Time-timeScale.md) affects. A `fixedDeltaTime` of 1 second in a game with a [Time.timeScale](Time-timeScale.md) of 0.5 means fixed updates occur every 2 seconds of real time.  
  
 **Note**: To support high-precision simulation and prevent time drift in long-running games, Unity uses a more complex internal representation for time steps. When you set `Time.fixedDeltaTime`, the value is quantized to align with the internal high-resolution grid. When this value is cast back to a float for the `fixedDeltaTime` getter, it can differ by a single bit (one unit of least precision) from the original value due to this internal conversion.  
  
 For more information on how this property relates to the other time properties, refer to [Time and Frame Rate Management](../Manual/managing-time-and-frame-rate.md) in the Unity manual.
