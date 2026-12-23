---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windowing.GameWindow.GetTitle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windowing.GameWindow.GetTitle.html"
source_sha256: 14f7db5687b98a757a739487c5b6ebdd5e2e475d02fd2a9f14afdd77af4663f6
---

# [GameWindow](Windowing.GameWindow.md).GetTitle

## Declaration

```csharp
public string GetTitle();
```

### Returns

**string**
The title of the window as a string.

### Description

Gets the title of the window.

```csharp
using UnityEngine;
using UnityEngine.Windowing;

public class WindowTitleExample : MonoBehaviour
{
    void Start()
    {
        var window = GameWindow.Main;
        string title = window.GetTitle();
        Debug.Log($"Window title: {title}");
    }
}
```
