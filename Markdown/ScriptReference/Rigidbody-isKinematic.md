---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-isKinematic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-isKinematic.html"
source_sha256: aaf0efefc3f952f7855764cb7c13f1e4dba3ef85642e0cf2b4c54d25a5335bd6
---

# [Rigidbody](Rigidbody.md).isKinematic

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public bool isKinematic;
```

### Description

Controls whether physics affects the rigidbody.

If isKinematic is enabled, Forces, collisions or joints will not affect the rigidbody anymore.
The rigidbody will be under full control of animation or script control by changing transform.position.
Kinematic bodies also affect the motion of other rigidbodies through collisions or joints.
Eg. can connect a kinematic rigidbody to a normal rigidbody with a joint
and the rigidbody will be constrained with the motion of the kinematic body.
Kinematic rigidbodies are also particularly useful for making characters which are normally driven by an animation,
but on certain events can be quickly turned into a ragdoll by setting isKinematic to false.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Rigidbody rb;

    void Start()
    {
        rb = GetComponent<Rigidbody>();
    }

    // Let the rigidbody take control and detect collisions.
    void EnableRagdoll()
    {
        rb.isKinematic = false;
        rb.detectCollisions = true;
    }

    // Let animation control the rigidbody and ignore collisions.
    void DisableRagdoll()
    {
        rb.isKinematic = true;
        rb.detectCollisions = false;
    }
}
```
