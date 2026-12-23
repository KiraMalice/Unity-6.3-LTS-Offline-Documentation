---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DrawGizmo-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DrawGizmo-ctor.html"
source_sha256: b8eb6463ffafdc277b844ebafe3e84563abe5f4601055cfa7d522869525ecdbd
---

# DrawGizmo Constructor

## Declaration

```csharp
public DrawGizmo(GizmoType gizmo);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gizmo | Flags to denote when the gizmo should be drawn. |

### Description

Defines when the gizmo should be invoked for drawing.

Additional resources: [GizmoType](GizmoType.md), [DrawGizmo](DrawGizmo.md).

```csharp
using UnityEngine;
using UnityEditor;

// Draw an image above the light when the light is not selected
// The icon has to be stored in Assets/Gizmos

public class ExampleScript : MonoBehaviour
{
    // Draw an image above the light when the light is not selected
    [DrawGizmo(GizmoType.NotInSelectionHierarchy | GizmoType.Pickable)]
    static void drawGizmo1(Light light, GizmoType gizmoType)
    {
        Vector3 position = light.transform.position;

        Gizmos.DrawIcon(position + Vector3.up, "ninja.jpg");
    }

    // Place a red sphere around a selected light.
    // Surround the sphere dark shaded when not selected.
    [DrawGizmo(GizmoType.Selected | GizmoType.NonSelected)]
    static void drawGizmo2(Light light, GizmoType gizmoType)
    {
        Vector3 position = light.transform.position;

        if ((gizmoType & GizmoType.Selected) != 0)
        {
            Gizmos.color = Color.red;
        }
        else
        {
            Gizmos.color = Color.red * 0.5f;
        }
        Gizmos.DrawSphere(position , 1);
    }
}
```

---

## Declaration

```csharp
public DrawGizmo(GizmoType gizmo,
Type drawnGizmoType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gizmo | Flags to denote when the gizmo should be drawn. |
| drawnGizmoType | Type of object for which the gizmo should be drawn. |

### Description

Same as above. `drawnGizmoType` determines of what type the object we are drawing the gizmo of has to be.

If drawnGizmoType is null, the type will be determined from the first parameter of the draw gizmo method.
If drawnGizmoType is not null, it must be the same type as, or a subtype of, the type of the first parameter.
