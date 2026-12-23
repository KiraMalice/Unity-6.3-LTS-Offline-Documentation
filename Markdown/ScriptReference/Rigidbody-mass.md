---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-mass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-mass.html"
source_sha256: 865b7e465d2dd36b3d3bbd0963af17e736501d29d3fea9979a2339c2cfc6493c
---

# [Rigidbody](Rigidbody.md).mass

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public float mass;
```

### Description

The mass of the rigidbody.

Different Rigidbodies with large differences in mass can make the physics simulation unstable.  
  
Higher mass objects push lower mass objects more when colliding. Think of a big truck, hitting a small car.  
  
A common mistake is to assume that heavy objects fall faster than light ones.
This is not true as the speed is dependent on gravity and damping.

```csharp
// Expose mass to allow adjustment from
// the inspector.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public float mass;
    public Rigidbody rb;

    void Start()
    {
        rb = GetComponent<Rigidbody>();
        rb.mass = mass;
    }
}
```
