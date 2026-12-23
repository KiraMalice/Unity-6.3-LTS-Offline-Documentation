---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.InvokeRepeating.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.InvokeRepeating.html"
source_sha256: 3ee21c5825e7d58e316d93d4b0602c6035a97d1bfa749ce23be231d32d9fd190
---

# [MonoBehaviour](MonoBehaviour.md).InvokeRepeating

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp
public void InvokeRepeating(string methodName,
float time,
float repeatRate);
```

### Parameters

| Parameter | Description |
| --- | --- |
| methodName | The name of a method to invoke. |
| time | Time to wait in seconds before the first invocation. |
| repeatRate | Interval in seconds between method invocations. |

### Description

Invokes the specified method after a specified delay, then repeatedly at the specified rate.

To cancel `InvokeRepeating`, use [MonoBehaviour.CancelInvoke](MonoBehaviour.CancelInvoke.md).  
  
The `time` and `repeatRate` parameters depend on [Time.timeScale](Time-timeScale.md). For example, a [Time.timeScale](Time-timeScale.md) of 2 effectively halves the real-time values of `time` and `repeatRate`, while a [Time.timeScale](Time-timeScale.md) of 0.5 doubles them. If [Time.timeScale](Time-timeScale.md) is 0, then the `method` is never invoked.  
  
You can't change the value of the `repeatRate` interval while `InvokeRepeating` is running. You must cancel and re-invoke to change it.

```csharp
using UnityEngine;
using System.Collections.Generic;

// After an initial 2 second wait, launch a projectile every 0.3 seconds

public class ExampleScript : MonoBehaviour
{
    public Rigidbody projectile;

    void Start()
    {
        InvokeRepeating(nameof(LaunchProjectile), 2.0f, 0.3f);
    }

    void LaunchProjectile()
    {
        Rigidbody instance = Instantiate(projectile);

        instance.velocity = Random.insideUnitSphere * 5;
    }
}
```
