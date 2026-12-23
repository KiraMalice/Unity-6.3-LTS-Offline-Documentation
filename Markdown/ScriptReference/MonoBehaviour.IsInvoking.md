---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.IsInvoking.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.IsInvoking.html"
source_sha256: 47b48e855cd3d9bc68f65aadc97b79208854528d81995791d5c18aab4f92cfe8
---

# [MonoBehaviour](MonoBehaviour.md).IsInvoking

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp
public bool IsInvoking(string methodName);
```

### Description

Is any invoke on `methodName` pending?

```csharp
using UnityEngine;
using System.Collections.Generic;

// Instantiates a projectile two seconds after the spacebar was pressed.
// LaunchProjectile is called when a previous RigidBody has finished the Invoke.

public class ExampleScript : MonoBehaviour
{
    public Rigidbody projectile;

    void Update()
    {
        if (Input.GetKeyDown(KeyCode.Space) && !IsInvoking(nameof(LaunchProjectile)))
            Invoke(nameof(LaunchProjectile), 2.0f);
    }

    void LaunchProjectile()
    {
        Rigidbody instance = Instantiate(projectile);
        instance.velocity = Random.insideUnitSphere * 5;
    }
}
```

---

## Declaration

```csharp
public bool IsInvoking();
```

### Description

Is any invoke pending on this MonoBehaviour?
