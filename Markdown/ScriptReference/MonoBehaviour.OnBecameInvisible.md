---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnBecameInvisible.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnBecameInvisible.html"
source_sha256: c62ce4353a541217595ae9e655c9c72655fa42bd3c04c27d6081e7afb65b1d8f
---

# [MonoBehaviour](MonoBehaviour.md).OnBecameInvisible()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

Called when the renderer is no longer visible to any camera.

This message is sent to all scripts attached to the renderer. [OnBecameVisible](MonoBehaviour.OnBecameVisible.md) and [OnBecameInvisible](MonoBehaviour.OnBecameInvisible.md) are useful to avoid computations that are only necessary when the object is visible.  
  
The Scene view camera in the Unity Editor is treated like a regular camera for visibility checks, so `OnBecameInvisible` can be called when objects are visible in the Scene view, even if the application isn't running. Scripts that execute in Edit mode can check [Application.isPlaying](Application-isPlaying.md) before running important logic in `OnBecameInvisible` to avoid unintended behavior in the Editor.  
  
`OnBecameInvisible` can be a [coroutine](../Manual/Coroutines.md).

```csharp
// Disables the behaviour when it is invisible

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnBecameInvisible()
    {
        enabled = false;
    }
}
```
