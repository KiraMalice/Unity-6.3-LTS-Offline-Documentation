---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectTransform-rect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectTransform-rect.html"
source_sha256: 46716ade11490f26acccbd3b2934ecab6219246f14ad6536becfc4271f1cb968
---

# [RectTransform](RectTransform.md).rect

## Declaration

```csharp
public Rect rect;
```

### Description

The calculated rectangle in the local space of the [Transform](Transform.md).

Unity automatically attaches these to UI elements. Manipulate aspects of the rectangle in the Inspector such as the position, dimensions, rotation, and scale.
This is read-only in a script.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    RectTransform rectTransform;

    void Start()
    {
        //Fetch the RectTransform from the GameObject
        rectTransform = GetComponent<RectTransform>();
    }

    void OnGUI()
    {
        //The Label shows the current Rect settings on the screen
        GUI.Label(new Rect(20, 20, 150, 80), "Rect : " + rectTransform.rect);
    }
}
```
