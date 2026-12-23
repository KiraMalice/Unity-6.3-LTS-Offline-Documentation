---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windowing.GameWindow.SetTitle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windowing.GameWindow.SetTitle.html"
source_sha256: cf7c246568adc6abb7244c9e036c1e33040fea0f2fadee79b96f6e5f88d330fd
---

# [GameWindow](Windowing.GameWindow.md).SetTitle

## Declaration

```csharp
public AsyncOperation SetTitle(string title);
```

### Parameters

| Parameter | Description |
| --- | --- |
| title | The new title for the window. |

### Returns

**AsyncOperation**
An [AsyncOperation](AsyncOperation.md) that represents the asynchronous operation.

### Description

Sets the title of the window.

```csharp
using UnityEngine;
using UnityEngine.Windowing;

public class SetWindowTitleExample : MonoBehaviour
{
    AsyncOperation asyncOperation = null;

    void Start()
    {
        var window = GameWindow.Main;
        asyncOperation = window.SetTitle("My Game Window");
    }

    void Update()
    {
        if (asyncOperation != null && asyncOperation.isDone)
        {
            Debug.Log("Window title set successfully.");
            asyncOperation = null;
        }
    }
}
```
