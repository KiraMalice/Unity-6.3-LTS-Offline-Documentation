---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.Invoke.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.Invoke.html"
source_sha256: 2c60b00e637ba94ef41b1c0129fd68b0cca4ae4dbb76302ad6194b8ce5c7d935
---

# [MonoBehaviour](MonoBehaviour.md).Invoke

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp
public void Invoke(string methodName,
float time);
```

### Description

Invokes the method `methodName` in time seconds.

If time is set to 0 and Invoke is called before the first frame update, the method is invoked at the next Update cycle before [MonoBehaviour.Update](MonoBehaviour.Update.md). In this case, it's better to call the function directly.  
  
Note: Setting time to negative values is identical to setting it to 0.  
  
In other cases, the order of execution of the method depends on the timing of the invocation.  
  
If you need to pass parameters to your method, consider using [Coroutine](Coroutine.md) instead. Coroutines also provide better performance.

```csharp
using UnityEngine;
using System.Collections.Generic;

public class ExampleScript : MonoBehaviour
{
    // Launches a projectile in 2 seconds

    Rigidbody projectile;

    void Start()
    {
        Invoke(nameof(LaunchProjectile), 2.0f);
    }

    void LaunchProjectile()
    {
        Rigidbody instance = Instantiate(projectile);
        instance.velocity = Random.insideUnitSphere * 5.0f;
    }
}
```
