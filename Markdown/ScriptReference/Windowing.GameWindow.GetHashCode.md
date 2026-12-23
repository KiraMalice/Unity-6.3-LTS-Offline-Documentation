---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windowing.GameWindow.GetHashCode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windowing.GameWindow.GetHashCode.html"
source_sha256: 805a1d50e42634f15f8bae124743c974f96776223a1439828a767aeffacd4cf9
---

# [GameWindow](Windowing.GameWindow.md).GetHashCode

## Declaration

```csharp
public int GetHashCode();
```

### Returns

**int**
The hash code for this window.

### Description

Returns the hash code for this window.

```csharp
using UnityEngine;
using UnityEngine.Windowing;

public class WindowHashExample : MonoBehaviour
{
    void Start()
    {
        var window = GameWindow.Main;
        int hash = window.GetHashCode();
        Debug.Log($"Window hash: {hash}");
    }
}
```
