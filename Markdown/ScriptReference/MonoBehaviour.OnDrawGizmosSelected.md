---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnDrawGizmosSelected.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnDrawGizmosSelected.html"
source_sha256: 07dee328f2869e051e0a1af748e12d0b9f394287de2c19b0df81e6adc7f1eeba
---

# [MonoBehaviour](MonoBehaviour.md).OnDrawGizmosSelected()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

Implement [OnDrawGizmosSelected](MonoBehaviour.OnDrawGizmosSelected.md) to draw a gizmo if the object is selected.

[Gizmos](Gizmos.md) are drawn only when the object is selected. Gizmos are not pickable.
This is used to ease setup. For example an explosion script could draw a sphere
showing the explosion radius.

```csharp
using UnityEngine;

public class GizmoTest : MonoBehaviour
{
    public float explosionRadius = 5.0f;

    void OnDrawGizmosSelected()
    {
        // Display the explosion radius when selected
        Gizmos.color = new Color(1, 1, 0, 0.75F);
        Gizmos.DrawSphere(transform.position, explosionRadius);
    }
}
```

Additional resources: [OnDrawGizmos](MonoBehaviour.OnDrawGizmos.md).
