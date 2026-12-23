---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-solverVelocityIterations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-solverVelocityIterations.html"
source_sha256: 0df639ed2d4e5fc751c97619a41c9cfbc3a040c6e767d8c5572c1aeef55a6043
---

# [Rigidbody](Rigidbody.md).solverVelocityIterations

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public int solverVelocityIterations;
```

### Description

The solverVelocityIterations affects how how accurately Rigidbody joints and collision contacts are resolved. Overrides [Physics.defaultSolverVelocityIterations](Physics-defaultSolverVelocityIterations.md). Must be positive.

Increasing this value will result in higher accuracy of the resulting exit velocity after a Rigidbody bounce.
If you are experiencing issues with jointed Rigidbodies or Ragdolls moving too much after collisions you can try to increase this value.  
  
Additional resources: [Rigidbody.solverIterations](Rigidbody-solverIterations.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Rigidbody rb = GetComponent<Rigidbody>();
        rb.solverVelocityIterations = 30;
    }
}
```
