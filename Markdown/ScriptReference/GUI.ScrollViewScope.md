---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.ScrollViewScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.ScrollViewScope.html"
source_sha256: 6c41919a60240bac930e4df5b6fe0d30861d7fbf30e1f6320ca4f8d53718aece
---

# ScrollViewScope

class in
UnityEngine

/

Implemented in:[UnityEngine.IMGUIModule](UnityEngine.IMGUIModule.md)

## Declaration

```csharp

```

### Description

Disposable helper class for managing [BeginScrollView](GUI.BeginScrollView.md) / [EndScrollView](GUI.EndScrollView.md).

[BeginScrollView](GUI.BeginScrollView.md) is called at construction, and [EndScrollView](GUI.EndScrollView.md) is called when the instance is disposed.
ScrollViews let you make a smaller area on-screen look 'into' a much larger area, using scrollbars placed on the sides of the ScrollView.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    // The position of the scrolling viewport
    public Vector2 scrollPosition = Vector2.zero;
    void OnGUI()
    {
        // An absolute-positioned example: We make a scrollview that has a really large client
        // rect and put it in a small rect on the screen.
        using (var scrollScope = new GUI.ScrollViewScope(new Rect(10, 300, 100, 100), scrollPosition, new Rect(0, 0, 220, 200)))
        {
            scrollPosition = scrollScope.scrollPosition;

            // Make four buttons - one in each corner. The coordinate system is defined
            // by the last parameter to the ScrollScope constructor.
            GUI.Button(new Rect(0, 0, 100, 20), "Top-left");
            GUI.Button(new Rect(120, 0, 100, 20), "Top-right");
            GUI.Button(new Rect(0, 180, 100, 20), "Bottom-left");
            GUI.Button(new Rect(120, 180, 100, 20), "Bottom-right");
        }
        // Now the scroll view is ended.
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [handleScrollWheel](GUI.ScrollViewScope-handleScrollWheel.md) | Whether this ScrollView should handle scroll wheel events. (default: true). |
| [scrollPosition](GUI.ScrollViewScope-scrollPosition.md) | The modified scrollPosition. Feed this back into the variable you pass in, as shown in the example. |

### Constructors

| Constructor | Description |
| --- | --- |
| [GUI.ScrollViewScope](GUI.ScrollViewScope-ctor.md) | Create a new ScrollViewScope and begin the corresponding ScrollView. |
