---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WaitForSeconds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WaitForSeconds.html"
source_sha256: 062bcc44a2a7937e0f83a924ecccae7c1ac0cf7c443ea173120e5f4d707390d0
---

# WaitForSeconds

class in
UnityEngine

/

Inherits from:[YieldInstruction](YieldInstruction.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Suspends the coroutine execution for the specified scaled time in seconds.

[WaitForSeconds](WaitForSeconds.md) can only be used with a `yield` statement in coroutines.  
  
The real time suspended is equal to the given time divided by [Time.timeScale](Time-timeScale.md). To wait using unscaled time, refer to [WaitForSecondsRealtime](WaitForSecondsRealtime.md).  
  
The actual length of time waited might not match the time specified for the following reasons:

- If you start `WaitForSeconds` with duration `t` in a long frame (for example, one which has a long operation which blocks the main thread such as some synchronous loading), the coroutine resumes `t` seconds after the end of the frame rather than `t` seconds after it was called.
- The coroutine might resume on the first frame after `t` seconds has passed rather than immediately after `t` seconds has passed.

```csharp
using UnityEngine;
using System.Collections;

public class WaitForSecondsExample : MonoBehaviour
{
    void Start()
    {
        //Start the coroutine we define below named ExampleCoroutine.
        StartCoroutine(ExampleCoroutine());
    }

    IEnumerator ExampleCoroutine()
    {
        //Print the time of when the function is first called.
        Debug.Log("Started Coroutine at timestamp : " + Time.time);

        //yield on a new YieldInstruction that waits for 5 seconds.
        yield return new WaitForSeconds(5);

        //After we have waited 5 seconds print the time again.
        Debug.Log("Finished Coroutine at timestamp : " + Time.time);
    }
}
```

Additional resources: [MonoBehaviour.StartCoroutine](MonoBehaviour.StartCoroutine.md), [AsyncOperation](AsyncOperation.md), [WaitForEndOfFrame](WaitForEndOfFrame.md), [WaitForFixedUpdate](WaitForFixedUpdate.md), [WaitForSecondsRealtime](WaitForSecondsRealtime.md), [WaitUntil](WaitUntil.md), [WaitWhile](WaitWhile.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [WaitForSeconds](WaitForSeconds-ctor.md) | Suspends the coroutine execution for the given amount of seconds using scaled time. |

### Inherited Members
