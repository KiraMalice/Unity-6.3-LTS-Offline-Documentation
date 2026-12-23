---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.MoveTowards.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.MoveTowards.html"
source_sha256: 8b4154511fefdabe16034f4a48f3e01a1a997480db7a9b4ebc94dc5259df9636
---

# [Mathf](Mathf.md).MoveTowards

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float MoveTowards(float current,
float target,
float maxDelta);
```

### Parameters

| Parameter | Description |
| --- | --- |
| current | The current value. |
| target | The value to move towards. |
| maxDelta | The maximum change applied to the current value. |

### Description

Moves a value `current` towards `target`.

This function is similar to [Mathf.Lerp](Mathf.Lerp.md) except that this function ensures the rate of change never exceeds `maxDelta` and that the current value is never greater than the `target` value.
Negative values of `maxDelta` pushes the value away from `target`.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    float currStrength;
    float maxStrength;
    float recoveryRate;

    void Update()
    {
        currStrength = Mathf.MoveTowards(currStrength, maxStrength, recoveryRate * Time.deltaTime);
    }
}
```
