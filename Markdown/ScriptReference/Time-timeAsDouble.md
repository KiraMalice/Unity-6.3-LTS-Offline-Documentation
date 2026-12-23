---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-timeAsDouble.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-timeAsDouble.html"
source_sha256: d0a52c1fa24060cd7db76f7995012e930b83dc0eb41d764024df496a637480e8
---

# [Time](Time.md).timeAsDouble

## Declaration

```csharp
public static double timeAsDouble;
```

### Description

The double precision time at the beginning of this frame (Read Only). This is the time in seconds since the start of the game.

`Time.timeAsDouble` is the amount of time in seconds that the application has been running for. It is read-only.  
  
This is the double precision version of [Time.time](Time-time.md). It offers more precision than a float or single value, particularly over extended periods of real-world time. In most cases, prefer [Time.timeAsDouble](Time-timeAsDouble.md) over [Time.time](Time-time.md) for greater precision.  
  
The application receives the current `Time.timeAsDouble` at the beginning of each frame, with the value increasing per frame. A `timeAsDouble` call per frame
receives the same value. When called from `FixedUpdate` it returns the [Time.fixedTimeAsDouble](Time-fixedTimeAsDouble.md) property.  
  
You can use `Time.timeAsDouble` for timestamping and measuring elapsed durations relative to the start of the application. For duration of the current frame and related per-frame accumulation or simulation steps, use [Time.deltaTime](Time-deltaTime.md) instead.  
  
The value of `Time.timeAsDouble` is undefined during `Awake` messages and starts after all messages are finished. `Time.timeAsDouble` does not update if the Editor is paused.
For a time value unaffected by pausing, refer to [Time.realtimeSinceStartupAsDouble](Time-realtimeSinceStartupAsDouble.md).

```csharp
//If the Fire1 button is pressed, a projectile
//will be Instantiated every 0.5 seconds.

using UnityEngine;
using System.Collections;

public class Example : MonoBehaviour
{
    public GameObject projectile;
    public float fireRate = 0.5f;
    private double nextFire = 0.0f;

    void Update()
    {
        if (Input.GetButton("Fire1") && Time.timeAsDouble > nextFire)
        {
            nextFire = Time.timeAsDouble + fireRate;
            Instantiate(projectile, transform.position, transform.rotation);
        }
    }
}
```
