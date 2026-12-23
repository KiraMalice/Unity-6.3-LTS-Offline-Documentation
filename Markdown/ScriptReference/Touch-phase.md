---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Touch-phase.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Touch-phase.html"
source_sha256: 1377c54c7b70b7b0c0981221b27dae9d0fd86ae16803e66221049e8f2bcb304f
---

# [Touch](Touch.md).phase

## Declaration

```csharp
public TouchPhase phase;
```

### Description

Describes the phase of the touch.

The touch `phase` refers to the action the finger has taken on the most recent frame update. Since a touch is tracked over its "lifetime" by the device, the start and end of a touch and movements in between can be reported on the frames they occur. The `phase` property can be used as the basis of a "switch' statement or as part of a more sophisticated state handling system.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Vector2 startPos;
    public Vector2 direction;
    public bool directionChosen;
    void Update()
    {
        // Track a single touch as a direction control.
        if (Input.touchCount > 0)
        {
            Touch touch = Input.GetTouch(0);

            // Handle finger movements based on touch phase.
            switch (touch.phase)
            {
                // Record initial touch position.
                case TouchPhase.Began:
                    startPos = touch.position;
                    directionChosen = false;
                    break;

                // Determine direction by comparing the current touch position with the initial one.
                case TouchPhase.Moved:
                    direction = touch.position - startPos;
                    break;

                // Report that a direction has been chosen when the finger is lifted.
                case TouchPhase.Ended:
                    directionChosen = true;
                    break;
            }
        }
        if (directionChosen)
        {
            // Something that uses the chosen direction...
        }
    }
}
```
