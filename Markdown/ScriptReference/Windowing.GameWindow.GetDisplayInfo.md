---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windowing.GameWindow.GetDisplayInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windowing.GameWindow.GetDisplayInfo.html"
source_sha256: 749c84ec14a2808b8afd4bb80e8195f68bbf1df3d81d91714a79672e1847ce7b
---

# [GameWindow](Windowing.GameWindow.md).GetDisplayInfo

## Declaration

```csharp
public DisplayInfo GetDisplayInfo();
```

### Returns

**DisplayInfo**
A [DisplayInfo](DisplayInfo.md) object with the display details.

### Description

Gets the display information of the display that holds the window.

```csharp
using UnityEngine;
using UnityEngine.Windowing;

public class DisplayInfoExample : MonoBehaviour
{
    void Start()
    {
        var window = GameWindow.Main;
        DisplayInfo info = window.GetDisplayInfo();
        Debug.Log($"Display: {info.name}, Resolution: {info.width}x{info.height}");
    }
}
```
