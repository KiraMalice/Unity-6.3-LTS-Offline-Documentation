---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WaitWhile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WaitWhile.html"
source_sha256: 3608deb960a158a51af9222d8ac47408cf5b1d158bcc0e67bc843cc6e3b4ccff
---

# WaitWhile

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

Suspends the coroutine execution until the supplied delegate evaluates to `false`.

`WaitWhile` can only be used with a `yield` statement in coroutines.  
  
The supplied delegate is executed each frame after [MonoBehaviour.Update](MonoBehaviour.Update.md) and before [MonoBehaviour.LateUpdate](MonoBehaviour.LateUpdate.md). When the delegate evaluates to `false`, the coroutine resumes.

```csharp
using UnityEngine;
using System.Collections;

public class WaitWhileExample : MonoBehaviour
{
    public int frame;

    void Start()
    {
        StartCoroutine(Example());
    }

    IEnumerator Example()
    {
        Debug.Log("Waiting for prince/princess to rescue me...");
        yield return new WaitWhile(() => frame < 10);
        Debug.Log("Finally I have been rescued!");
    }

    void Update()
    {
        if (frame <= 10)
        {
            Debug.Log("Frame: " + frame);
            frame++;
        }
    }
}
```

Additional resources: [AsyncOperation](AsyncOperation.md), [WaitForEndOfFrame](WaitForEndOfFrame.md), [WaitForFixedUpdate](WaitForFixedUpdate.md), [WaitForSeconds](WaitForSeconds.md), [WaitForSecondsRealtime](WaitForSecondsRealtime.md), [WaitUntil](WaitUntil.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [WaitWhile](WaitWhile-ctor.md) | Initializes a yield instruction with a given delegate to be evaluated. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [keepWaiting](CustomYieldInstruction-keepWaiting.md) | Indicates if coroutine should be kept suspended. |
