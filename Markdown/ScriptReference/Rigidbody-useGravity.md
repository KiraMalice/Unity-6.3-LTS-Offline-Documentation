---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-useGravity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-useGravity.html"
source_sha256: 0558a9f34369c0d1afa139bda63378350e704c951ccdd4d00e96d3a42a1720cb
---

# [Rigidbody](Rigidbody.md).useGravity

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public bool useGravity;
```

### Description

Controls whether gravity affects this rigidbody.

If set to false the rigidbody will behave as in outer space.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Collider coll;

    void Start()
    {
        coll = GetComponent<Collider>();
        coll.isTrigger = true;
    }

    // Disables gravity on all rigidbodies entering this collider.
    void OnTriggerEnter(Collider other)
    {
        if (other.attachedRigidbody)
            other.attachedRigidbody.useGravity = false;
    }
}
```
