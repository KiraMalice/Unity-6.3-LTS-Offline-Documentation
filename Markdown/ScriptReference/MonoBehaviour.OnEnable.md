---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnEnable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnEnable.html"
source_sha256: eae6059cfedb3f3585d324eb54b60ab126f0b75d83993e98c9370091d54b67d2
---

# [MonoBehaviour](MonoBehaviour.md).OnEnable()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

Called when a component of an active GameObject is first enabled.

`OnEnable` is called in the following scenarios:

- When entering Play mode, if the GameObject is active ([GameObject.activeInHierarchy](GameObject-activeInHierarchy.md) == `true`) and the script component is enabled ([Behaviour.enabled](Behaviour-enabled.md) == `true`).
- When enabling the script component at runtime (via code or the Inspector), if the GameObject is already active.
- When activating the GameObject (or one of its inactive parent GameObjects) at runtime, if the script component is already enabled.

`OnEnable` is always called after [MonoBehaviour.Awake](MonoBehaviour.Awake.md) and before [MonoBehaviour.Start](MonoBehaviour.Start.md) on entering Play Mode.  
  
`OnEnable` cannot be a [coroutine](../Manual/Coroutines.md).  
  
Additional resources: [MonoBehaviour.OnDisable](MonoBehaviour.OnDisable.md).

```csharp
// Implement OnDisable and OnEnable script functions.
// These functions will be called when the script component
// is enabled.
// This example also supports the Editor. The Update function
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
