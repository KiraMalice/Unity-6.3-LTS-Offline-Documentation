---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnDrawGizmos.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnDrawGizmos.html"
source_sha256: c1ff2a5d460d2f75dda15ebc7a2ef4b821236579aa763b142ef71fb2a86da1aa
---

# [MonoBehaviour](MonoBehaviour.md).OnDrawGizmos()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

Implement OnDrawGizmos if you want to draw gizmos that can be pickable and are always drawn.

Allows you to quickly pick important objects in your Scene.
When you select a child GameObject's gizmo, it selects the parent GameObject. this is because pickability is based on the callback’s host GameObject, not the transform used for drawing.
To make a child GameObject’s gizmo directly selectable, implement `OnDrawGizmos` or `OnDrawGizmosSelected` on the child GameObject’s component.  
  
`OnDrawGizmos` uses a mouse position that is relative to the Scene View.  
  
**Note**: If **Auto-hide gizmos** is enabled in the Scene View [preferences](../Manual/preferences-scene-view.md), then `OnDrawGizmos` is not called on components that are collapsed in the Inspector.  
  
Use [MonoBehaviour.OnDrawGizmosSelected](MonoBehaviour.OnDrawGizmosSelected.md) to draw gizmos when the GameObject is selected.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnDrawGizmos()
    {
        // Draw a yellow sphere at the transform's position
        Gizmos.color = Color.yellow;
        Gizmos.DrawSphere(transform.position, 1);
    }
}
```

Additional resources: [OnDrawGizmosSelected](MonoBehaviour.OnDrawGizmosSelected.md).
