---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handheld.Vibrate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handheld.Vibrate.html"
source_sha256: 2d0c66109b567740921925df298832886306d60d9bfaeff1ec52f304e29437bb
---

# [Handheld](Handheld.md).Vibrate

## Declaration

```csharp
public static void Vibrate();
```

### Description

Triggers device vibration.

**Note:** Duration of vibration is determined by the operating system of the target platform.
To configure advanced vibration settings, use platform specific libraries.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnGUI()
    {
        if (GUI.Button(new Rect(0, 10, 100, 32), "Vibrate!"))
            Handheld.Vibrate();
    }
}
```
