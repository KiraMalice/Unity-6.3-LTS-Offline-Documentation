---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gizmos.DrawIcon.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gizmos.DrawIcon.html"
source_sha256: 6a83f2254c0cd453605c2fd0844f33c8147f38fbc3045c93927a42081bb1c07c
---

# [Gizmos](Gizmos.md).DrawIcon

## Declaration

```csharp
public static void DrawIcon(Vector3 center,
string name,
bool allowScaling = true);
```

## Declaration

```csharp
public static void DrawIcon(Vector3 center,
string name,
bool allowScaling = true,
Color tint = Color(255,255,255,255));
```

### Parameters

| Parameter | Description |
| --- | --- |
| center | The location of the icon in world space. |
| name | The file name of the image relative to the **Assets/Gizmos** folder. |
| allowScaling | Whether the icon is permitted to be scaled. |
| tint | A tint applied to the icon. (Optional). |

### Description

Draw an icon at a position in the Scene view.

Place the image file in the **Assets/Gizmos** folder.  
  
DrawIcon can be used to allow important objects in your game to be selected quickly.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnDrawGizmos()
    {
        // Draws the Light bulb icon at position of the object.
        // Because we draw it inside OnDrawGizmos the icon is also pickable
        // in the scene view.

        Gizmos.DrawIcon(transform.position, "Light Gizmo.tiff", true, Color.red);
    }
}
```
