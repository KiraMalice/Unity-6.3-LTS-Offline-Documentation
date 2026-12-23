---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-memoryUsageChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-memoryUsageChanged.html"
source_sha256: 7ad2d6e9826baa3f1e778ddfcac37e193f1fd8ca455a82a9ff02ee704ac672eb
---

# [Application](Application.md).memoryUsageChanged

## Declaration

```csharp

```

### Description

Informs about significant changes in the application's memory usage.

This event occurs when there are significant changes in the application's memory usage, such as an increase to a dangerous level or a drop to a much safer level.  
  
You can use this event to balance your application's memory usage for device capability. For example, you can lower the resource intensity of your application when memory usage becomes critical.  
  
iOS, Android, and Universal Windows Platform (UWP) support this event, but not every platform supports all possible [ApplicationMemoryUsage](ApplicationMemoryUsage.md) values.

- Android supports [Medium](ApplicationMemoryUsage.Medium.md), [High](ApplicationMemoryUsage.High.md), and [Critical](ApplicationMemoryUsage.Critical.md).   
  **Note:** When targeting [GameActivity](https://developer.android.com/games/agdk/game-activity), only [Critical](ApplicationMemoryUsage.Critical.md) is supported.
- iOS supports [Critical](ApplicationMemoryUsage.Critical.md).
- UWP supports [Low](ApplicationMemoryUsage.Low.md), [Medium](ApplicationMemoryUsage.Medium.md), [High](ApplicationMemoryUsage.High.md), and [Critical](ApplicationMemoryUsage.Critical.md).

```csharp
using System;
using UnityEngine;

public class Sample : MonoBehaviour
{
    void Start()
    {
        Application.memoryUsageChanged += OnMemoryUsageChanged;
    }

    void OnMemoryUsageChanged(in ApplicationMemoryUsageChange newUsage)
    {
        if (newUsage.memoryUsage == ApplicationMemoryUsage.Critical)
        {
            // release resources here
            Resources.UnloadUnusedAssets();
            GC.Collect();
        }
    }
}
```

This code sample shows how to perform garbage collection if the application is critically low on memory.
