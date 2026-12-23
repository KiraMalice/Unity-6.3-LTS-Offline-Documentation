---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.Reset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.Reset.html"
source_sha256: 9c8c359662f5ad7af139d609888e19544d6f90a561a6a07639117dc3c3b5c263
---

# [MonoBehaviour](MonoBehaviour.md).Reset()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

Reset a component to default values.

Reset is called when you select **Reset** in the Inspector's context menu or when you add a component for the first time, either by dragging and dropping in the Inspector or by calling [GameObject.AddComponent](GameObject.AddComponent.md) from an Editor script.  
  
Reset is most commonly used to give good default values in the Inspector.  
  
**Note**: `Reset` is only called in Edit mode. If you add components at runtime, `Reset` won't be called.

```csharp
// Sets target to a default value.
// This could be used in a follow camera.

using UnityEngine;

public class Example : MonoBehaviour
{
    public GameObject target;

    void Reset()
    {
        //Output the message to the Console
        Debug.Log("Reset");
        if (!target)
            target = GameObject.FindWithTag("Player");
    }
}
```
