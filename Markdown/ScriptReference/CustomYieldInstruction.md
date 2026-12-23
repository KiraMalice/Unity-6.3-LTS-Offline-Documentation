---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CustomYieldInstruction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CustomYieldInstruction.html"
source_sha256: 503ad56425bd799bc18bb4f7d718b0975bdf01441b5610957878928ff30100e2
---

# CustomYieldInstruction

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Base class for custom yield instructions to suspend coroutines.

Inherit from `CustomYieldInstruction` to create custom yield instructions that suspend coroutine execution until a specified event happens.  
  
The [keepWaiting](CustomYieldInstruction-keepWaiting.md) property determines whether the coroutine must keep waiting or can resume execution. Unity queries [keepWaiting](CustomYieldInstruction-keepWaiting.md) each frame after [MonoBehaviour.Update](MonoBehaviour.Update.md)
and before [MonoBehaviour.LateUpdate](MonoBehaviour.LateUpdate.md). To keep the coroutine suspended, return `true`. To resume execution, return `false`

```csharp
// Example showing how a CustomYieldInstruction script file
// can be used.  This waits for the left button to go up and then
// waits for the right button to go down.
using System.Collections;
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Update()
    {
        if (Input.GetMouseButtonUp(0))
        {
            Debug.Log("Left mouse button up");
            StartCoroutine(waitForMouseDown());
        }
    }

    public IEnumerator waitForMouseDown()
    {
        yield return new WaitForMouseDown();
        Debug.Log("Right mouse button pressed");
    }
}
```

The following script implements the overridable version of
`keepWaiting`:

```csharp
using UnityEngine;

public class WaitForMouseDown : CustomYieldInstruction
{
    public override bool keepWaiting
    {
        get
        {
            return !Input.GetMouseButtonDown(1);
        }
    }

    public WaitForMouseDown()
    {
        Debug.Log("Waiting for Mouse right button down");
    }
}
```

```csharp
using System.Collections;
using UnityEngine;
using System;

// Implementation of WaitWhile yield instruction. This can be later used as:
// yield return new WaitWhile(() => Princess.isInCastle);
class WaitWhile1 : CustomYieldInstruction
{
    Func<bool> m_Predicate;

    public override bool keepWaiting { get { return m_Predicate(); } }

    public WaitWhile1(Func<bool> predicate) { m_Predicate = predicate; }
}
```

To have more control and implement more complex yield instructions you can inherit directly from the `System.Collections.IEnumerator` class. In this case, implement the `MoveNext` method as you would implement the [keepWaiting](CustomYieldInstruction-keepWaiting.md) property. You can also return an object in the `Current` property, which is processed by Unity's coroutine scheduler after executing `MoveNext`. For example, if `Current` returns another object inheriting from `IEnumerator`, then the current enumerator is suspended until the returned one has completed.

```csharp
using System;
using System.Collections;

// Same WaitWhile implemented by inheriting from IEnumerator.
class WaitWhile2 : IEnumerator
{
    Func<bool> m_Predicate;

    public object Current { get { return null; } }

    public bool MoveNext() { return m_Predicate(); }

    public void Reset() {}

    public WaitWhile2(Func<bool> predicate) { m_Predicate = predicate; }
}
```

### Properties

| Property | Description |
| --- | --- |
| [keepWaiting](CustomYieldInstruction-keepWaiting.md) | Indicates if coroutine should be kept suspended. |
