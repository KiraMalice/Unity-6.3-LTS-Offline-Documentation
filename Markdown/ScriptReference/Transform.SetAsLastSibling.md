---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.SetAsLastSibling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.SetAsLastSibling.html"
source_sha256: 22355cecd5b89cdd2ec6bab2d7cb34b50796ef3eca3ac0877e06d1c2e82e6439
---

# [Transform](Transform.md).SetAsLastSibling

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public void SetAsLastSibling();
```

### Description

Move the transform to the end of the local transform list.

```csharp
using UnityEngine;
using System.Collections;
using UnityEngine.UI; //Required when using UI Elements.
using UnityEngine.EventSystems; // Required when using event data.

public class ExampleClass : MonoBehaviour, IPointerDownHandler
{
    public RectTransform panelRectTransform;

    //Invoked when the mouse pointer goes down on a UI element.
    public void OnPointerDown(PointerEventData data)
    {
        // Puts the panel to the front as it is now the last UI element to be drawn.
        panelRectTransform.SetAsLastSibling();
    }
}
```
