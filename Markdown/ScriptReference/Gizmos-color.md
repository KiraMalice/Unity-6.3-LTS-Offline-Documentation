---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gizmos-color.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gizmos-color.html"
source_sha256: 2873a06d509ed2dcb6df07cfa34bb02b0df905d6720d43d09f02fba66c74bf87
---

# [Gizmos](Gizmos.md).color

## Declaration

```csharp
public static Color color;
```

### Description

Sets the [Color](Color.md) of the gizmos that are drawn next.

You can apply any color to gizmos. You can make a gizmo transparent by setting the alpha component of [Color](Color.md) to a value lower than 1. The following example shows how to create a red gizmo.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void OnDrawGizmosSelected()
    {
        // Draws a 5 unit long red line in front of the object
        Gizmos.color = Color.red;
        Vector3 direction = transform.TransformDirection(Vector3.forward) * 5;
        Gizmos.DrawRay(transform.position, direction);
    }
}
```
