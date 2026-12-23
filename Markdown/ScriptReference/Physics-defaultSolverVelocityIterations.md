---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics-defaultSolverVelocityIterations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics-defaultSolverVelocityIterations.html"
source_sha256: a173fa8e754f68530d1b0b35a05250975153a4bddc224ef0d37fcbcda4751137
---

# [Physics](Physics.md).defaultSolverVelocityIterations

## Declaration

```csharp
public static int defaultSolverVelocityIterations;
```

### Description

The defaultSolverVelocityIterations affects how accurately the Rigidbody joints and collision contacts are resolved. (default 1). Must be positive.

Increasing this value will result in higher accuracy of the resulting exit velocity after a Rigidbody bounce.
If you are experiencing issues with jointed Rigidbodies or Ragdolls moving too much after collisions you can try to increase this value.  
  
This value is usually changed in `Edit->Project Settings->Physics` inspector instead of from scripts.  
  
**Note:** Changing the defaultSolverVelocityIterations does not affect already created Rigidbodies. To change an existing Rigidbody please use [Rigidbody.solverVelocityIterations](Rigidbody-solverVelocityIterations.md).  
  
Additional resources: [Physics.defaultSolverIterations](Physics-defaultSolverIterations.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Physics.defaultSolverVelocityIterations = 10;
    }
}
```
