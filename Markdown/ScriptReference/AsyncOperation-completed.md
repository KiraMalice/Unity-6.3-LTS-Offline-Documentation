---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AsyncOperation-completed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AsyncOperation-completed.html"
source_sha256: a8ccddf7a6e8e6a8f9e17faa6af8f1825e7eaa2373fee1773b85e296d0b32d41
---

# [AsyncOperation](AsyncOperation.md).completed

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The [AsyncOperation](AsyncOperation.md) which has completed. This can be useful if you want to use the same event handler function with multiple different operations. |

### Description

Raised when this AsyncOperation operation has completed.

This event offers an alternative to yielding on the operation in a coroutine, or to checking the [AsyncOperation.isDone](AsyncOperation-isDone.md) property every frame. It's the most efficient choice when you don't otherwise need to regularly run code based on the operation state - for example, if you don't plan to update a progress bar with the operation's [AsyncOperation.progress](AsyncOperation-progress.md).  
  
The event fires at the same point in the frame as when coroutines are executed, just after [MonoBehaviour.Update](MonoBehaviour.Update.md) methods have run.  
  
An event handler registered in the same frame as the call that creates it is invoked next frame, even if the operation is able to complete synchronously. If a handler is registered after the operation has completed and has already invoked the complete event, the handler is called immediately and synchronously.  
  
In the following example, a game loads parts of the game world additively. To prevent users from seeing into the next section before it finishes loading, a door is used to block their progress. Once the next section has finished loading, the door's opening animation plays. The example component can be placed on a trigger volume in front of the door, so it activates when the user's character approaches the door.

```csharp
using UnityEngine;
using UnityEngine.SceneManagement;

public class LoadNextAreaTrigger : MonoBehaviour
{
    public string nextAreaSceneName;
    public Animator door;

    public void OnTriggerEnter(Collider other)
    {
        if (!enabled || other.tag != "Player") return;

        var loadOp = SceneManager.LoadSceneAsync(nextAreaSceneName, LoadSceneMode.Additive);
        loadOp.completed += AreaFinishedLoading;

        // Disable this component so the trigger does not fire a second time
        enabled = false;
    }

    private void AreaFinishedLoading(AsyncOperation op)
    {
        door.SetTrigger("UnlockAndOpen");
    }
}
```
