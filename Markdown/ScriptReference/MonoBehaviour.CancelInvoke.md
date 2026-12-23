---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.CancelInvoke.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.CancelInvoke.html"
source_sha256: 34eb2fa6075e9f838332e67cf3b038f9818382d526974e18105fc1da0cdaf6e3
---

# [MonoBehaviour](MonoBehaviour.md).CancelInvoke

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp
public void CancelInvoke();
```

### Description

Cancels all Invoke calls on this MonoBehaviour.

```csharp
using UnityEngine;
using System.Collections.Generic;

public class ExampleScript : MonoBehaviour
{
    public GameObject projectile;

    void Start()
    {
        // Starting in 2 seconds, a projectile will be launched every 0.3 seconds
        InvokeRepeating(nameof(LaunchProjectile), 2, 0.3F);
    }

    void LaunchProjectile()
    {
        // Create a projectile GameObject and set its velocity to a random direction
        GameObject instance = Instantiate(projectile);
        Rigidbody rigidbody = instance.GetComponent<Rigidbody>();

        rigidbody.velocity = Random.insideUnitSphere * 5;
    }

    void Update()
    {
        // Cancel all Invoke calls
        if (Input.GetButton("Fire1"))
            CancelInvoke();
    }
}
```

---

## Declaration

```csharp
public void CancelInvoke(string methodName);
```

### Description

Cancels all Invoke calls with name `methodName` on this behaviour.

```csharp
using UnityEngine;
using System.Collections.Generic;

public class ExampleScript : MonoBehaviour
{
    public GameObject projectile;

    void Start()
    {
        // Starting in 2 seconds, a projectile will be launched every 0.3 seconds
        InvokeRepeating(nameof(LaunchProjectile), 2, 0.3F);
    }

    void LaunchProjectile()
    {
        // Create a projectile GameObject and set its velocity to a random direction
        GameObject instance = Instantiate(projectile);
        Rigidbody rigidbody = instance.GetComponent<Rigidbody>();

        rigidbody.velocity = Random.insideUnitSphere * 5;
    }

    void Update()
    {
        // Cancel only the LaunchProjectile invoke
        if (Input.GetButton("Fire1"))
            CancelInvoke(nameof(LaunchProjectile));
    }
}
```
