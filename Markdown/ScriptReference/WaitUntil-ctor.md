---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WaitUntil-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WaitUntil-ctor.html"
source_sha256: 1d1276f9adf240d3c087af5e707d5cebe6f485769933dad6af1af106828eea94
---

# WaitUntil Constructor

## Declaration

```csharp
public WaitUntil(Func<bool> predicate);
```

### Parameters

| Parameter | Description |
| --- | --- |
| predicate | Supplied delegate will be evaluated each frame after [MonoBehaviour.Update](MonoBehaviour.Update.md) and before [MonoBehaviour.LateUpdate](MonoBehaviour.LateUpdate.md) until delegate returns `true`. |

### Description

Initializes a yield instruction with a given delegate to be evaluated.

---

## Declaration

```csharp
public WaitUntil(Func<bool> predicate,
TimeSpan timeout,
Unity.Android.Gradle.Manifest.Action onTimeout,
WaitTimeoutMode timeoutMode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| predicate | Supplied delegate will be evaluated each frame after [MonoBehaviour.Update](MonoBehaviour.Update.md) and before [MonoBehaviour.LateUpdate](MonoBehaviour.LateUpdate.md) until delegate returns `true`. |
| timeout | Maximum time to wait after creation of the instance for the predicate to return `true`. |
| onTimeout | The action to perform when the `timeout` is reached. Only performed if the predicate fails to return `true` before the maximum time specified. |
| timeoutMode | Mode in which to measure time to determine `timeout`. Real time by default. Can be set to in-game time, which is scaled according to the value of [Time.timeScale](Time-timeScale.md). |

### Description

Initializes a yield instruction with a given delegate to be evaluated.

```csharp
using UnityEngine;
using System;
using System.Collections;

public class WaitUntilExample : MonoBehaviour
{
    public bool buttonPressed;

    void Start()
    {
        StartCoroutine(Example());
    }

    IEnumerator Example()
    {
        Debug.Log("Waiting for button to be pressed...");
        yield return new WaitUntil(() => buttonPressed, TimeSpan.FromSeconds(3), () => Debug.Log("button was not pressed in time!"));
    }
}
```
