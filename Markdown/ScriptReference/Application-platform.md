---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-platform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-platform.html"
source_sha256: 5b6834575dc31c3943a25f0a10bc250b539b23de8e8199d7fd031b72357d812b
---

# [Application](Application.md).platform

## Declaration

```csharp
public static RuntimePlatform platform;
```

### Description

Returns the platform the game is running on (Read Only).

Use this property if you need to do some platform dependent work.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        if (Application.platform == RuntimePlatform.WindowsPlayer)
            Debug.Log("Do something special here");
    }
}
```

Additional resources: [RuntimePlatform](RuntimePlatform.md) enum, [SystemInfo](SystemInfo.md) class.
