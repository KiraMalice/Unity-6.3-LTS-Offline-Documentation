---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WaitForSecondsRealtime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WaitForSecondsRealtime.html"
source_sha256: 35b732d25f0aedc55e892ad519ac44bdcaa65ef6f9d490f54f0374fa30a32f01
---

# WaitForSecondsRealtime

class in
UnityEngine

/

Inherits from:[CustomYieldInstruction](CustomYieldInstruction.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Suspends the coroutine execution for the specified real (unscaled) time in seconds.

`WaitForSecondsRealtime` can only be used with a `yield` statement in coroutines.  
  
To wait using scaled time, refer to [WaitForSeconds](WaitForSeconds.md).

```csharp
using UnityEngine;
using System.Collections;

public class WaitForSecondsExample : MonoBehaviour
{
    void Start()
    {
        StartCoroutine(Example());
    }

    IEnumerator Example()
    {
        print(Time.time);
        yield return new WaitForSecondsRealtime(5);
        print(Time.time);
    }
}
```

See Also [MonoBehaviour.StartCoroutine](MonoBehaviour.StartCoroutine.md).

### Properties

| Property | Description |
| --- | --- |
| [waitTime](WaitForSecondsRealtime-waitTime.md) | The given amount of seconds that the yield instruction will wait for. |

### Constructors

| Constructor | Description |
| --- | --- |
| [WaitForSecondsRealtime](WaitForSecondsRealtime-ctor.md) | Creates a yield instruction to wait for a given number of seconds using unscaled time. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [keepWaiting](CustomYieldInstruction-keepWaiting.md) | Indicates if coroutine should be kept suspended. |
