---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AsyncOperation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AsyncOperation.html"
source_sha256: d79c333340235d6f9a2ed8180c910dfef5ebda83b5013d26c0587fcf4d935ddc
---

# AsyncOperation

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

Class representing an asynchronous operation, which can be used as a yield instruction in a coroutine or awaited with the await operator.

`AsyncOperation` inherits from [YieldInstruction](YieldInstruction.md) and can be `yield` returned from a coroutine. You can also perform actions like the following:

- Check its progress without any coroutine, for example checking [AsyncOperation.isDone](AsyncOperation-isDone.md) or [AsyncOperation.progress](AsyncOperation-progress.md) inside [MonoBehaviour.Update](MonoBehaviour.Update.md).
- Subscribe to its completed event [AsyncOperation.completed](AsyncOperation-completed.md) to receive a callback when it finishes.
- Adjust properties such as [AsyncOperation.allowSceneActivation](AsyncOperation-allowSceneActivation.md) while it's running.
- Await its completion with the `await` key word as part of Unity's [Awaitable](Awaitable.md) support.

Additional resources: [SceneManager.LoadSceneAsync](SceneManagement.SceneManager.LoadSceneAsync.md), [AssetBundle.LoadAssetAsync](AssetBundle.LoadAssetAsync.md), [Resources.LoadAsync](Resources.LoadAsync.md).

```csharp
using System.Collections;
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    public void Start()
    {
        StartCoroutine(Example_AsyncTests());
    }

    public IEnumerator Example_AsyncTests()
    {
        Debug.Log("Start of AsyncLoad Example");
        
        var load = UnityEngine.Resources.LoadAsync("");
        yield return load;
        yield return null;
        
        Debug.Log("End of AsyncLoad Example");
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [allowSceneActivation](AsyncOperation-allowSceneActivation.md) | Allows a scene to be activated as soon as it's ready. |
| [isDone](AsyncOperation-isDone.md) | When the value is true, then the operation has finished. Otherwise, the operation is in progress. (Read Only) |
| [priority](AsyncOperation-priority.md) | Integer representing the execution order priority of this AsyncOperation. |
| [progress](AsyncOperation-progress.md) | A floating point value representing the operation's current state of progress toward completion, where 1.0 represents completion. (Read Only) |

### Events

| Event | Description |
| --- | --- |
| [completed](AsyncOperation-completed.md) | Raised when this AsyncOperation operation has completed. |

### Inherited Members
