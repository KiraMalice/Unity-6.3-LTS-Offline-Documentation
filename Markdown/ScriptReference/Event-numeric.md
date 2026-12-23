---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-numeric.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-numeric.html"
source_sha256: 4fe66c7b43723eb200dd65dde8a0191f3ec98f98df1cc402e7ae3b6b41102f5d
---

# [Event](Event.md).numeric

## Declaration

```csharp
public bool numeric;
```

### Description

Is the current keypress on the numeric keyboard? (Read Only)

Use this flag to destinguish between main & numeric keys.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Creates a Label and prints Numeric Key pad is on/off
    // depending on the state of the numlock key.
    void OnGUI()
    {
        Event e = Event.current;
        if (e.numeric)
        {
            GUI.Label(new Rect(10, 10, 150, 20), "Numeric Key pad is on");
        }
        else
        {
            GUI.Label(new Rect(10, 10, 150, 20), "Numeric Key pad is off");
        }
    }
}
```
