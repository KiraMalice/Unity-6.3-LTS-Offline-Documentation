---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Display.Activate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Display.Activate.html"
source_sha256: 197997413f817344269051412e908344e72b55bf9848e8f8af6acb66a1ce0204
---

# [Display](Display.md).Activate

## Declaration

```csharp
public void Activate();
```

### Description

Activates an external display. For example, a secondary monitor connected to the system.

Creates a window with screen width and screen height, and with the default refresh rate.  
  
Displays have the following indices in the [Display.displays](Display-displays.md) array:

- The primary display is `0`.
- Secondary displays are `1` to `7`.

Make sure an external display is connected before you activate it.  
  
This method works only on desktop platforms.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Check the number of monitors connected.
        if (Display.displays.Length > 1)
        {
            // Activate the display 1 (second monitor connected to the system).
            Display.displays[1].Activate();
        }
    }
}
```

---

## Declaration

```csharp
public void Activate(int width,
int height,
RefreshRate refreshRate);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | Windows platforms only. Width of the window to open. |
| height | Windows platforms only. Height of the window to open. |
| refreshRate | Refresh Rate of the window to open. |

### Description

Windows platforms only. Activates an external display with a specific width, height and refresh rate. For example, a secondary monitor connected to the system.

This method only works fully on Windows platforms. If you use this method on Linux or macOS platforms, the display uses the screen width and height.   
  
Displays have the following indices in the [Display.displays](Display-displays.md) array:

- The primary display is `0`.
- Secondary displays are `1` to `7`.

Make sure an external display is connected before you activate it.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Check the number of monitors connected.
        if (Display.displays.Length > 1)
        {
            // Activate the display 1 (second monitor connected to the system).
            Display.displays[1].Activate(0, 0, new RefreshRate() { numerator = 60, denominator = 1 });
        }
    }
}
```
