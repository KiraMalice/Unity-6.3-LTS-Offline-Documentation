---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CharacterController-radius.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CharacterController-radius.html"
source_sha256: 48fa20342bacbf8571ab26b507fbea724b6a62d41f8e29008a8c147431f5ca16
---

# [CharacterController](CharacterController.md).radius

[Switch to Manual](../Manual/class-CharacterController.md "Go to CharacterController Component in the Manual")

## Declaration

```csharp
public float radius;
```

### Description

The radius of the character's capsule.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Set the controller radius to 0.3f
    CharacterController controller;

    void Start()
    {
        controller = GetComponent<CharacterController>();
        controller.radius = 0.3f;
    }
}
```
