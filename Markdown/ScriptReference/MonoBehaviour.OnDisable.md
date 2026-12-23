---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnDisable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnDisable.html"
source_sha256: 5c37de968e2d48a042dd54b9e05b27849fa78cab2853e07e48b95b6255cc529b
---

# [MonoBehaviour](MonoBehaviour.md).OnDisable()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

Called when a component itself is disabled or its parent GameObject is deactivated.

`OnDisable` is called in the following scenarios:

- When a component of an active GameObject is disabled via code or the Inspector.
- When an enabled component's parent GameObject is deactivated.
- When the component or parent GameObject is destroyed by calling [Object.Destroy](Object.Destroy.md).
- When the scene is unloaded.
- When scripts are reloaded as part of a domain reload.

`OnDisable` cannot be a [coroutine](../Manual/Coroutines.md).  
  
Additional resources: [MonoBehaviour.OnEnable](MonoBehaviour.OnEnable.md).

```csharp
// Implement OnDisable and OnEnable script functions.
// These functions will be called when the attached GameObject
// is activated/deactivated or the script component is enabled/disabled.
// This example also supports running in the Editor. The Update function
// will be called, for example, when the position of the
// GameObject is changed.

using UnityEngine;

[ExecuteInEditMode]
public class PrintOnOff : MonoBehaviour
{
    void OnDisable()
    {
        Debug.Log("PrintOnDisable: script was disabled");
    }

    void OnEnable()
    {
        Debug.Log("PrintOnEnable: script was enabled");
    }

    void Update()
    {
#if UNITY_EDITOR
        Debug.Log("Editor causes this Update");
#endif
    }
}
```
