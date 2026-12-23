---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windowing.GameWindow.GetPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windowing.GameWindow.GetPosition.html"
source_sha256: b3aa9c62305318f7b02115900f60377e8671549810b3905ca984ce6716168be6
---

# [GameWindow](Windowing.GameWindow.md).GetPosition

## Declaration

```csharp
public Vector2Int GetPosition();
```

### Returns

**Vector2Int**
A [Vector2Int](Vector2Int.md) that represents the position of the window.

### Description

Gets the position of the window relative to the top-left corner of the screen.

```csharp
using UnityEngine;
using UnityEngine.Windowing;

public class WindowPositionExample : MonoBehaviour
{
    void Start()
    {
        var window = GameWindow.Main;
        Vector2Int pos = window.GetPosition();
        Debug.Log($"Window position: {pos.x}, {pos.y}");
    }
}
```
