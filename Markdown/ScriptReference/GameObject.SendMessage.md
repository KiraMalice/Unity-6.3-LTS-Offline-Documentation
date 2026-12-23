---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject.SendMessage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject.SendMessage.html"
source_sha256: 59da7c366a35e4c2d8ef0f2254eeca74941b1d66c475ec4586dc9e1053a91c0b
---

# [GameObject](GameObject.md).SendMessage

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public void SendMessage(string methodName,
object value = null,
SendMessageOptions options = SendMessageOptions.RequireReceiver);
```

### Parameters

| Parameter | Description |
| --- | --- |
| methodName | The name of the MonoBehaviour method to call. |
| value | An optional parameter value to pass to the called method. |
| options | Whether an error should be raised if the method doesn't exist on the target object. |

### Description

Calls the specified method on every MonoBehaviour attached to the GameObject.

A `value` parameter specified for a method that doesn't accept parameters is ignored.
If `options` is set to [SendMessageOptions.RequireReceiver](SendMessageOptions.RequireReceiver.md) an error is printed if the message is not picked up by any component.  
  
**Note**: Messages are not sent to MonoBehaviours attached to objects for which [GameObject.activeSelf](GameObject-activeSelf.md) or [GameObject.activeInHierarchy](GameObject-activeInHierarchy.md) are `false`.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Calls the function ApplyDamage with a value of 5
        // Every script attached to the GameObject
        // that has an ApplyDamage function will be called.
        gameObject.SendMessage("ApplyDamage", 5.0);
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

Additional resources: [MonoBehaviour](MonoBehaviour.md), [GameObject.SendMessageUpwards](GameObject.SendMessageUpwards.md)
