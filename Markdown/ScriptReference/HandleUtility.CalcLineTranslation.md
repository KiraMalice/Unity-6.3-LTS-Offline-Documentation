---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.CalcLineTranslation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.CalcLineTranslation.html"
source_sha256: 11c1e8437443ccfc41516e3ce0a13084c4bed09369b22c6b11dd4d9efab137ff
---

# [HandleUtility](HandleUtility.md).CalcLineTranslation

## Declaration

```csharp
public static float CalcLineTranslation(Vector2 src,
Vector2 dest,
Vector3 srcPosition,
Vector3 constraintDir);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | The source point of the drag. |
| dest | The destination point of the drag. |
| srcPosition | The 3D position the dragged object had at `src` ray. |
| constraintDir | Normalized 3D direction of constrained movement. |

### Returns

**float**
The distance travelled along constraintDir.

### Description

Map a mouse drag onto a movement along a line in 3D space.

Certain types of Handles (such as arrows) involve movement along a line in 3D space. For example, the Transform's position arrows move the object along its local X, Y or Z axis as the mouse is dragged. The CalcLineTranslation function converts the movement of the mouse into constrained movement along a 3D line in the familiar way used by Unity's built-in tools.
