---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.LateUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.LateUpdate.html"
source_sha256: 60e918c3ac0ff7f5a94b1334f3a3071d6140c12c1859b43a2f69f88b18f2ae3e
---

# [MonoBehaviour](MonoBehaviour.md).LateUpdate()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

LateUpdate is called every frame, if the [Behaviour](Behaviour.md) is enabled.

LateUpdate is called after all Update functions have been called.
This is useful to order script execution. For example a follow camera should always be implemented in LateUpdate
because it tracks objects that might have moved inside Update.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void LateUpdate()
    {
        transform.Translate(0, Time.deltaTime, 0);
    }
}
```

In order to get the elapsed time since last call to LateUpdate, use [Time.deltaTime](Time-deltaTime.md).
This function is only called if the [Behaviour](Behaviour.md) is enabled.
Override this function in order to provide your component's functionality.
