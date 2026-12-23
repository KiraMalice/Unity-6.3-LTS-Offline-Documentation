---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnBecameVisible.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnBecameVisible.html"
source_sha256: d3cae04ab551c16d26e57a3a642813cd0b7761572e78f2cc0a2dc54fbc7552f8
---

# [MonoBehaviour](MonoBehaviour.md).OnBecameVisible()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

Called when the renderer becomes visible to any camera.

This message is sent to all scripts attached to the renderer. `OnBecameVisible` and [MonoBehaviour.OnBecameInvisible](MonoBehaviour.OnBecameInvisible.md) are useful to avoid computations that are only necessary when the object is visible.  
  
The Scene view camera in the Unity Editor is treated like a regular camera for visibility checks, so `OnBecameVisible` can be called when objects are visible in the Scene view, even if the application isn't running. Scripts that execute in Edit mode can check [Application.isPlaying](Application-isPlaying.md) before running important logic in `OnBecameVisible` to avoid unintended behavior in the Editor.  
  
`OnBecameVisible` can be a [coroutine](../Manual/Coroutines.md).

```csharp
// Enables the behaviour when it is visible

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnBecameVisible()
    {
        enabled = true;
    }
}
```
