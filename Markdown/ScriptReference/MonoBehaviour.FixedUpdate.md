---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.FixedUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.FixedUpdate.html"
source_sha256: 90830d86a801c9478f709eb3331df9259fa353063a6d25f800ad86a8155bd167
---

# [MonoBehaviour](MonoBehaviour.md).FixedUpdate()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

Update called at regular, fixed intervals as part of Unity's physics update loop.

The interval between calls is determined by the value of [Time.fixedDeltaTime](Time-fixedDeltaTime.md). You can modify this value from code or by updating the **Fixed Timestep** value in the Unity Editor's [Time settings](../Manual/class-TimeManager.md). The default is 0.02 seconds (50 calls per second).  
  
Use `FixedUpdate` to perform physics system calculations. For example, use `FixedUpdate` when applying a force to a [Rigidbody](Rigidbody.md).  
  
Unlike [MonoBehaviour.Update](MonoBehaviour.Update.md), which is called once per rendered frame, `FixedUpdate` may be called zero, one, or multiple times per frame depending on the frame rate and simulation needs. This ensures that physics calculations remain consistent and deterministic, regardless of how fast the game renders frames. Use [Application.targetFrameRate](Application-targetFrameRate.md) to set a target frame rate. For more information on managing frame rate variation, refer to [Handling variation in time](../Manual/time-handling-variations.md).  
  
The following example compares the number of `Update` calls against the number of `FixedUpdate` calls.

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEngine;

// GameObject.FixedUpdate example.
//
// Measure frame rate comparing FixedUpdate against Update.
// Show the rates every second.

public class ExampleScript : MonoBehaviour
{
    private float updateCount = 0;
    private float fixedUpdateCount = 0;
    private float updateUpdateCountPerSecond;
    private float updateFixedUpdateCountPerSecond;

    void Awake()
    {
        // Uncommenting this will cause framerate to drop to 10 frames per second.
        // This will mean that FixedUpdate is called more often than Update.
        //Application.targetFrameRate = 10;
        StartCoroutine(Loop());
    }

    // Increase the number of calls to Update.
    void Update()
    {
        updateCount += 1;
    }

    // Increase the number of calls to FixedUpdate.
    void FixedUpdate()
    {
        fixedUpdateCount += 1;
    }

    // Show the number of calls to both messages.
    void OnGUI()
    {
        GUIStyle fontSize = new GUIStyle(GUI.skin.GetStyle("label"));
        fontSize.fontSize = 24;
        GUI.Label(new Rect(100, 100, 200, 50), "Update: " + updateUpdateCountPerSecond.ToString(), fontSize);
        GUI.Label(new Rect(100, 150, 200, 50), "FixedUpdate: " + updateFixedUpdateCountPerSecond.ToString(), fontSize);
    }

    // Update both CountsPerSecond values every second.
    IEnumerator Loop()
    {
        while (true)
        {
            yield return new WaitForSeconds(1);
            updateUpdateCountPerSecond = updateCount;
            updateFixedUpdateCountPerSecond = fixedUpdateCount;

            updateCount = 0;
            fixedUpdateCount = 0;
        }
    }
}
```
