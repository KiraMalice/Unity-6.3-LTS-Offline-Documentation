---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics-defaultSolverIterations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics-defaultSolverIterations.html"
source_sha256: da4c1c3475e811aba9623b6f44df1ad4862ddc2b9913b1b05389d5bc4c9eaa23
---

# [Physics](Physics.md).defaultSolverIterations

## Declaration

```csharp
public static int defaultSolverIterations;
```

### Description

The defaultSolverIterations determines how accurately Rigidbody joints and collision contacts are resolved. (default 6). Must be positive.

If you are having trouble with connected Rigidbodies oscillating and behaving erratically setting
a higher solver iteration count may improve their stability (but is slower).  
  
This value is usually changed in `Edit->Project Settings->Physics` inspector instead of from scripts.  
  
**Note:** Changing the defaultSolverIterations does not affect already created Rigidbodies. To change an existing Rigidbody please use [Rigidbody.solverIterations](Rigidbody-solverIterations.md).  
  
Additional resources: [Physics.defaultSolverVelocityIterations](Physics-defaultSolverVelocityIterations.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Physics.defaultSolverIterations = 10;
    }
}
```
