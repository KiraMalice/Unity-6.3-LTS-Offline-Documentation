---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WaitUntil.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WaitUntil.html"
source_sha256: 684a6196669b846e65483e2f8e388b02a9a8833f32a8f805b67fb9e29ead6d47
---

# WaitUntil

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

Suspends the coroutine execution until the supplied delegate evaluates to `true`.

`WaitUntil` can only be used with a `yield` statement in coroutines.  
  
The supplied delegate is executed each frame after [MonoBehaviour.Update](MonoBehaviour.Update.md) and before [MonoBehaviour.LateUpdate](MonoBehaviour.LateUpdate.md). When the delegate evaluates to `true`, the coroutine resumes.  
  
Additional resources: [AsyncOperation](AsyncOperation.md), [WaitForEndOfFrame](WaitForEndOfFrame.md), [WaitForFixedUpdate](WaitForFixedUpdate.md), [WaitForSeconds](WaitForSeconds.md), [WaitForSecondsRealtime](WaitForSecondsRealtime.md), [WaitWhile](WaitWhile.md).

```csharp
using UnityEngine;
using System.Collections;

public class WaitUntilExample : MonoBehaviour
{
    public int frame;

    void Start()
    {
        StartCoroutine(Example());
    }

    IEnumerator Example()
    {
        Debug.Log("Waiting for princess to be rescued...");
        yield return new WaitUntil(() => frame >= 10);
        Debug.Log("Princess was rescued!");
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

### Constructors

| Constructor | Description |
| --- | --- |
| [WaitUntil](WaitUntil-ctor.md) | Initializes a yield instruction with a given delegate to be evaluated. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [keepWaiting](CustomYieldInstruction-keepWaiting.md) | Indicates if coroutine should be kept suspended. |
