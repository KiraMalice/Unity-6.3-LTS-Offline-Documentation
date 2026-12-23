---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIElement.HitTest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIElement.HitTest.html"
source_sha256: c480f8c89aefe2f3be4619651a310fc9fc018c6706e59c2ded7906cf9c7ae164
---

**Removed**

# [GUIElement](GUIElement.md).HitTest

## Declaration

```csharp
Obsolete 


public bool HitTest(Vector3 screenPosition);
```

## Declaration

```csharp
Obsolete 


public bool HitTest(Vector3 screenPosition,
Camera camera = null);
```

### Description

Is a point on screen inside the element?

Returns true if the `screenPosition` is contained in this GUIElement. `screenPosition` is specified in
screen coordinates, like the values returned by the [Input.mousePosition](Input-mousePosition.md) property.
If no `camera` is given a camera filling the entire game window will be assumed.  
  
Note that if the position is inside the element, `true` will be returned even if
the game object belongs to Ignore Raycast layer (normally mouse events are not sent
to Ignore Raycast objects).  
  
Additional resources: GUILayer.HitTest.
