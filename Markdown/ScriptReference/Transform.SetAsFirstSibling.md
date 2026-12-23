---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.SetAsFirstSibling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.SetAsFirstSibling.html"
source_sha256: 441467fe84514be2fcdb4e19f5b1e4d02bef16d34356a130a24041744c0d471a
---

# [Transform](Transform.md).SetAsFirstSibling

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public void SetAsFirstSibling();
```

### Description

Move the transform to the start of the local transform list.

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
        // Puts the panel to the back as it is now the first UI element to be drawn.
        panelRectTransform.SetAsFirstSibling();
    }
}
```
