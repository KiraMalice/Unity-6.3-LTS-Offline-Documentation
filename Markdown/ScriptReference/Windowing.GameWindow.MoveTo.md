---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windowing.GameWindow.MoveTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windowing.GameWindow.MoveTo.html"
source_sha256: 52e9460dfbfa2c9f6811ee3adf779668a9cc493ad229b37cba9a2b9a49a94c50
---

# [GameWindow](Windowing.GameWindow.md).MoveTo

## Declaration

```csharp
public AsyncOperation MoveTo(Vector2Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The new position as a Vector2Int. |

### Returns

**AsyncOperation**
An [AsyncOperation](AsyncOperation.md) representing the asynchronous operation.

### Description

Moves the window to a new position on its current display asynchronously.

```csharp
using UnityEngine;
using UnityEngine.Windowing;

public class MoveWindowExample : MonoBehaviour
{
    AsyncOperation asyncOperation = null;

    void Start()
    {
        var window = GameWindow.Main;
        asyncOperation = window.MoveTo(new Vector2Int(100, 100));
    }

    void Update()
    {
        if (asyncOperation != null && asyncOperation.isDone)
        {
            Debug.Log("Window moved successfully.");
            asyncOperation = null;
        }
    }
}
```

---

## Declaration

```csharp
public AsyncOperation MoveTo(ref DisplayInfo display,
Vector2Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| display | The display information as a [DisplayInfo](DisplayInfo.md). |
| position | The new position as a Vector2Int. |

### Returns

**AsyncOperation**
An [AsyncOperation](AsyncOperation.md) that represents the asynchronous operation.

### Description

Moves the window to a new position on the specified display asynchronously.

```csharp
using UnityEngine;
using UnityEngine.Windowing;

public class MoveWindowToDisplayExample : MonoBehaviour
{
    AsyncOperation asyncOperation = null;

    void Start()
    {
        var window = GameWindow.Main;
        DisplayInfo display = window.GetDisplayInfo();
        asyncOperation = window.MoveTo(display, new Vector2Int(200, 200));
    }

    void Update()
    {
        if (asyncOperation != null && asyncOperation.isDone)
        {
            Debug.Log("Window moved to display successfully.");
            asyncOperation = null;
        }
    }
}
```
