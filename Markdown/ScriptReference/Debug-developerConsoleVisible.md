---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Debug-developerConsoleVisible.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Debug-developerConsoleVisible.html"
source_sha256: 7acc7cd5170fbbd0230c2ee793c9eb1123d0539f9f14b89bf0b021373fe83586
---

# [Debug](Debug.md).developerConsoleVisible

[Switch to Manual](../Manual/class-Debug.md "Go to Debug Component in the Manual")

## Declaration

```csharp
public static bool developerConsoleVisible;
```

### Description

Controls whether the development console is visible.

The developer console is a window that can appear when a development build of your project is running. It is similar to the Console window in the Editor, but appears at runtime. The development console automatically appears when an error has been logged, and [Debug.developerConsoleEnabled](Debug-developerConsoleEnabled.md) is true. For example:

```csharp
using UnityEngine;

public class LogErrorScript : MonoBehaviour
{
    void Start()
    {
        Debug.LogError("I am an Error");
    }
}
```

You can close the development console when opened by using:

```csharp
using UnityEngine;

public class CloseDevConsoleScript : MonoBehaviour
{
    void Start()
    {
        Debug.developerConsoleVisible = false;
    }
}
```

You can reopen the development console if at least one entry exists in the console by using:

```csharp
using UnityEngine;

public class OpenDevConsoleScript : MonoBehaviour
{
    void Start()
    {
        Debug.developerConsoleVisible = true;
    }
}
```
