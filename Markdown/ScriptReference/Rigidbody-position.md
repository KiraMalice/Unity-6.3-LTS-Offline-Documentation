---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-position.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-position.html"
source_sha256: ed21f22dbecc6b58a02e9fe2a82e9a861b921cc22f24b7761ced63691913c222
---

# [Rigidbody](Rigidbody.md).position

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public Vector3 position;
```

### Description

The position of the rigidbody.

[Rigidbody.position](Rigidbody-position.md) allows you to get and set the position of a Rigidbody using the physics engine. If you change the position of a Rigidbody using [Rigidbody.position](Rigidbody-position.md), the transform will be updated after the next physics simulation step. This is faster than updating the position using [Transform.position](Transform-position.md), as the latter will cause all attached Colliders to recalculate their positions relative to the Rigidbody.  
  
If you want to continuously move a rigidbody use [Rigidbody.MovePosition](Rigidbody.MovePosition.md) instead, which takes interpolation into account.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        GetComponent<Rigidbody>().position = Vector3.zero;
    }
}
```
