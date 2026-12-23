---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windowing.GameWindow.IsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windowing.GameWindow.IsValid.html"
source_sha256: 94dc02f49f2086d92be0ec05d54362f462f487e29852b50d14ad185ceae51898
---

# [GameWindow](Windowing.GameWindow.md).IsValid

## Declaration

```csharp
public bool IsValid();
```

### Returns

**bool**
True if this window is valid and not destroyed.

### Description

Returns true if this window is valid and not destroyed.

```csharp
using UnityEngine;
using UnityEngine.Windowing;

public class IsWindowValidExample : MonoBehaviour
{
    void Start()
    {
        var window = GameWindow.Main;
        bool valid = window.IsValid();
        Debug.Log($"Is window valid: {valid}");
    }
}
```
