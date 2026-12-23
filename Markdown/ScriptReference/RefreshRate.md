---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RefreshRate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RefreshRate.html"
source_sha256: 9ad6f3f47e449aa34b531e1d7b843a01a7e09e50bab616a5ec97f44f92c5608e
---

# RefreshRate

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents the display refresh rate, or the number of frames the display can show per second.

A display refresh rate is always a rational number expressed as a fraction with a numerator and a denominator. For example, a 59.94 Hz display might have a numerator of 60000 and a denominator of 1001.  
  
Pass a `RefreshRate` to [Screen.SetResolution](Screen.SetResolution.md) to request a specific refresh rate. To find the rates a display supports, read [Resolution.refreshRateRatio](Resolution-refreshRateRatio.md) from each entry in [Screen.resolutions](Screen-resolutions.md).  
  
**Note:** [Screen.SetResolution](Screen.SetResolution.md) applies the requested refresh rate only in [FullScreenMode.ExclusiveFullScreen](FullScreenMode.ExclusiveFullScreen.md). Only the Windows standalone Player supports this mode, and only when it uses the D3D11 or D3D12 graphics API. In all other cases, the request falls back to [FullScreenMode.FullScreenWindow](FullScreenMode.FullScreenWindow.md), which keeps the display's current refresh rate.  
  
Additional resources: [Resolution](Resolution.md), [Screen.currentResolution](Screen-currentResolution.md), [Screen.SetResolution](Screen.SetResolution.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints the refresh rate of every mode the monitor supports.
    void Start()
    {
        foreach (Resolution resolution in Screen.resolutions)
        {
            RefreshRate rate = resolution.refreshRateRatio;

            // A 59.94 Hz mode reports as 60000/1001.
            Debug.Log(resolution.width + "x" + resolution.height + " at " +
                      rate.numerator + "/" + rate.denominator +
                      " (" + rate.value + " Hz)");
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [denominator](RefreshRate-denominator.md) | Denominator of the refresh rate fraction. |
| [numerator](RefreshRate-numerator.md) | Numerator of the refresh rate fraction. |
| [value](RefreshRate-value.md) | The numerical value of the refresh rate in hertz. |

### Public Methods

| Method | Description |
| --- | --- |
| [Equals](RefreshRate.Equals.md) | Returns true if the refresh rates are equal. |
| [GetHashCode](RefreshRate.GetHashCode.md) | Returns the hash code for this refresh rate. |

### Operators

| Operator | Description |
| --- | --- |
| [operator !=](RefreshRate-operator_ne.md) | Returns true if two refresh rates are unequal. |
| [operator ==](RefreshRate-operator_eq.md) | Returns true if two refresh rates are equal. |
