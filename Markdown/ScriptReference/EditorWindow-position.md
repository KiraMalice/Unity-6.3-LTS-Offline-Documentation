---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow-position.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow-position.html"
source_sha256: 0101b696373e8c78df4f8c7d93326c46b068b845582b2712e25d3d6f77200a8b
---

# [EditorWindow](EditorWindow.md).position

## Declaration

```csharp
public Rect position;
```

### Description

The desired position of the window in screen space.

Setting this value will undock the window if it is docked.  
  
![](../../StaticFiles/ScriptRefImages/EditorWindowPosition.png)  
*Create an undocked editor window with position.*

```csharp
// The position of the window is displayed when it is
// external from Unity.

using UnityEngine;
using UnityEditor;
using UnityEngine.UIElements;

public class PositionExample : EditorWindow
{
    Vector2Int p1;
    bool showButton = true;

    [MenuItem("Examples/Window Position")]
    static void Init()
    {
        GetWindow<PositionExample>("position");
    }

    void CreateGUI()
    {
        Rect r = position;
        var label = new Label("Position: " + r.x + "x" + r.y);
        rootVisualElement.Add(label);
        
        var field = new Vector2IntField("Set the position:");
        rootVisualElement.Add(field);
        if (showButton)
        {
            var button = new Button(() => {
                r.x = field.value.x;
                r.y = field.value.y;

                position = r;
            });
            button.text = "Accept new position";
            rootVisualElement.Add(button);
        }
    }
}
```
