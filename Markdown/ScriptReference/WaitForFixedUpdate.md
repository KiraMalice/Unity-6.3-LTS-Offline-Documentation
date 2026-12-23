---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WaitForFixedUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WaitForFixedUpdate.html"
source_sha256: 9c43c1d8136b273eccf7fc10d2a3da1c69dfed6dc2aa239306b4d27e8ac04a3c
---

# WaitForFixedUpdate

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

Suspends coroutine execution until the next fixed update.

`WaitForFixedUpdate` can only be used with a `yield` statement in coroutines.  
  
Additional resources: [AsyncOperation](AsyncOperation.md), [WaitForEndOfFrame](WaitForEndOfFrame.md), [WaitForSeconds](WaitForSeconds.md), [WaitForSecondsRealtime](WaitForSecondsRealtime.md), [WaitUntil](WaitUntil.md), [WaitWhile](WaitWhile.md).

```csharp
using System.Collections;
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    public void Start()
    {
        StartCoroutine(Example_WaitForFixedUpdate_Coroutine());
    }

    public IEnumerator Example_WaitForFixedUpdate_Coroutine()
    {
        Debug.Log("Start of WaitForFixedUpdate Example");
        
        yield return new WaitForFixedUpdate();
        
        Debug.Log("End of WaitForFixedUpdate Example");
    }
}
```

### Inherited Members
