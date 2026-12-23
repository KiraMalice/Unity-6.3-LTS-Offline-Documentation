---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CharacterController-collisionFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CharacterController-collisionFlags.html"
source_sha256: 6c273e85219e1363a651aacf0d032b0f0e9e900e88e16537dd63f407fd09351b
---

# [CharacterController](CharacterController.md).collisionFlags

[Switch to Manual](../Manual/class-CharacterController.md "Go to CharacterController Component in the Manual")

## Declaration

```csharp
public CollisionFlags collisionFlags;
```

### Description

What part of the capsule collided with the environment during the last CharacterController.Move call.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    CharacterController controller;

    void Start()
    {
        controller = GetComponent<CharacterController>();
    }

    void Update()
    {
        if ((controller.collisionFlags & CollisionFlags.Above) != 0)
        {
            print("touched the ceiling");
        }
    }
}
```
