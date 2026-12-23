---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject.BroadcastMessage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject.BroadcastMessage.html"
source_sha256: 5a3efe0ac20ebf7273cd086c221f894169ce7aacbd3d1c59ddf8d7486c9d0f5f
---

# [GameObject](GameObject.md).BroadcastMessage

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public void BroadcastMessage(string methodName,
object parameter = null,
SendMessageOptions options = SendMessageOptions.RequireReceiver);
```

### Parameters

| Parameter | Description |
| --- | --- |
| methodName | The name of the MonoBehaviour method to call. |
| parameter | An optional parameter value to pass to the called method. |
| options | Whether an error should be raised if the method doesn't exist on the target object. |

### Description

Calls the specified method on every MonoBehaviour attached to the GameObject or any of its children.

A `parameter` specified for a method that doesn't accept parameters is ignored.
If `options` is set to [SendMessageOptions.RequireReceiver](SendMessageOptions.RequireReceiver.md) an error is printed when the message is not picked up by any component.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        /// Calls the function ApplyDamage with a value of 5
        /// // Every script attached to the GameObject and all its children
        // that has a ApplyDamage function will be called.
        gameObject.BroadcastMessage("ApplyDamage", 5.0);
    }
}


public class Example2 : MonoBehaviour
{
    public void ApplyDamage(float damage)
    {
        print(damage);
    }
}
```

Additional resources: MonoBeheaviour, [GameObject.SendMessage](GameObject.SendMessage.md), [GameObject.SendMessageUpwards](GameObject.SendMessageUpwards.md)
