---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-time.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-time.html"
source_sha256: 4479cacd30c956eff12e4fbee863bd2bc3b9e4a4080020e562e1a21d20eec7b1
---

# [Time](Time.md).time

## Declaration

```csharp
public static float time;
```

### Description

The time at the beginning of the current frame in seconds since the start of the application (Read Only).

This is the time in seconds since the start of the application, which [Time.timeScale](Time-timeScale.md) scales and [Time.maximumDeltaTime](Time-maximumDeltaTime.md) adjusts.
When called from inside [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md), it returns [Time.fixedTime](Time-fixedTime.md).  
  
This value is undefined during Awake messages and starts after all of these messages are finished. This value does not update if the Editor is paused.
See [Time.realtimeSinceStartup](Time-realtimeSinceStartup.md) for a time value that is unaffected by pausing.  
  
See [Time and Frame Rate Management](../Manual/managing-time-and-frame-rate.md) in the User Manual for more information about how this property relates to the other Time properties.

```csharp
//If the Fire1 button is pressed, a projectile
//will be Instantiated every 0.5 seconds.

using UnityEngine;
using System.Collections;

public class Example : MonoBehaviour
{
    public GameObject projectile;
    public float fireRate = 0.5f;
    private float nextFire = 0.0f;

    void Update()
    {
        if (Input.GetButton("Fire1") && Time.time > nextFire)
        {
            nextFire = Time.time + fireRate;
            Instantiate(projectile, transform.position, transform.rotation);
        }
    }
}
```
