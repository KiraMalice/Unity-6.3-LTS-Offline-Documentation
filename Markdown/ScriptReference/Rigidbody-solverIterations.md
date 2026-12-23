---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-solverIterations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-solverIterations.html"
source_sha256: f8727d80cba6817b1cc08193fa70db02f6c7d13f96b612c9ef596efeb3667cef
---

# [Rigidbody](Rigidbody.md).solverIterations

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public int solverIterations;
```

### Description

The solverIterations determines how accurately Rigidbody joints and collision contacts are resolved. Overrides [Physics.defaultSolverIterations](Physics-defaultSolverIterations.md). Must be positive.

If you are having trouble with connected Rigidbodies oscillating and behaving erratically setting
a higher solver iteration count may improve their stability (but is slower).  
  
Additional resources: [Rigidbody.solverVelocityIterations](Rigidbody-solverVelocityIterations.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Rigidbody rb = GetComponent<Rigidbody>();
        rb.solverIterations = 30;
    }
}
```
