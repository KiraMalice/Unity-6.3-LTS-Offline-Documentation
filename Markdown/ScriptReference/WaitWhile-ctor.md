---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WaitWhile-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WaitWhile-ctor.html"
source_sha256: 516f9141f6071573b37a2074c1acb6509390344ace6157a41eb96ab312d8f30d
---

# WaitWhile Constructor

## Declaration

```csharp
public WaitWhile(Func<bool> predicate);
```

### Parameters

| Parameter | Description |
| --- | --- |
| predicate | The supplied delegate will be evaluated each frame after [MonoBehaviour.Update](MonoBehaviour.Update.md) and before [MonoBehaviour.LateUpdate](MonoBehaviour.LateUpdate.md) until delegate returns `false`. |

### Description

Initializes a yield instruction with a given delegate to be evaluated.

---

## Declaration

```csharp
public WaitWhile(Func<bool> predicate,
TimeSpan timeout,
Unity.Android.Gradle.Manifest.Action onTimeout,
WaitTimeoutMode timeoutMode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| predicate | The supplied delegate will be evaluated each frame after [MonoBehaviour.Update](MonoBehaviour.Update.md) and before [MonoBehaviour.LateUpdate](MonoBehaviour.LateUpdate.md) until delegate returns `false`. |
| timeout | Maximum time to wait after creation of the instance for the predicate to return `false`. |
| onTimeout | The action to perform when the `timeout` is reached. Only performed if the predicate fails to return `false` before the maximum time specified. |
| timeoutMode | Mode in which to measure time to determine `timeout`. Real time by default. Can be set to in-game time, which is scaled according to the value of [Time.timeScale](Time-timeScale.md). |

### Description

Initializes a yield instruction with a given delegate to be evaluated.

```csharp
using UnityEngine;
using System;
using System.Collections;

public class WaitWhileExample : MonoBehaviour
{
    public bool buttonPressed;

    void Start()
    {
        StartCoroutine(Example());
    }

    IEnumerator Example()
    {
        Debug.Log("Waiting for button to be pressed...");
        yield return new WaitWhile(() => !buttonPressed, TimeSpan.FromSeconds(3), () => Debug.Log("button was not pressed in time!"));
    }
}
```
