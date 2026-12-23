---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ControllerColliderHit-moveLength.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ControllerColliderHit-moveLength.html"
source_sha256: a7a1e55e3085b51569cd93b4bd64ade6859c35b578d5add9254b9b16d6ed6bae
---

# [ControllerColliderHit](ControllerColliderHit.md).moveLength

## Declaration

```csharp
public float moveLength;
```

### Description

How far the character has travelled until it hit the collider.

Note that this can be different from what you pass to [CharacterController.Move](CharacterController.Move.md), because the initial movement vector is decomposed into a set of movements, according to [CharacterController.stepOffset](CharacterController-stepOffset.md).  
  
Additional resources: [ControllerColliderHit.moveDirection](ControllerColliderHit-moveDirection.md).

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void OnControllerColliderHit(ControllerColliderHit hit)
    {
        Debug.Log(hit.moveLength);
    }
}
```
