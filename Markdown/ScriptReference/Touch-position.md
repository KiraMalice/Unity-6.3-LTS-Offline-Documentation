---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Touch-position.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Touch-position.html"
source_sha256: 0dc7bb936ec113eb9dcb6efc0f7564aac28651564a131299298633d37aae49a8
---

# [Touch](Touch.md).position

## Declaration

```csharp
public Vector2 position;
```

### Description

The position of the touch in screen space pixel coordinates.

Position returns the current position of a touch contact as it's dragged. If you need the original position of the touch see [Touch.rawPosition](Touch-rawPosition.md).  
  
The bottom-left of the screen or window is at (0, 0). The top-right of the screen or window is at (Screen.width, Screen.height).

```csharp
// This script outputs the position of an active touch contact

// Attach this script to a GameObject
// Create a Text GameObject (GameObject>UI>Text)
// Attach the Text to the Text field in the Inspector window of your GameObject

using UnityEngine;
using UnityEngine.UI;

public class TouchPositionExample : MonoBehaviour
{
    public Text m_Text;

    void Update()
    {
        if (Input.touchCount > 0)
        {
            Touch touch = Input.GetTouch(0);

            // Update the Text on the screen depending on current position of the touch each frame
            m_Text.text = "Touch Position : " + touch.position;
        }
        else
        {
            m_Text.text = "No touch contacts";
        }
    }
}
```
