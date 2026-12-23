---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject.SendMessageUpwards.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject.SendMessageUpwards.html"
source_sha256: d646dcb8c0232148de0112075f9608bb21f42499ca9e4852db63167030348f54
---

# [GameObject](GameObject.md).SendMessageUpwards

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public void SendMessageUpwards(string methodName,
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

Calls the specified method on every MonoBehaviour attached to the GameObject and on every ancestor of the behaviour.

A `value` parameter specified for a method that doesn't accept parameters is ignored.
If `options` is set to [SendMessageOptions.RequireReceiver](SendMessageOptions.RequireReceiver.md) an error is printed when the message is not picked up by any component.  
  
**Note**: Messages are not sent to MonoBehaviours attached to objects for which [GameObject.activeSelf](GameObject-activeSelf.md) or [GameObject.activeInHierarchy](GameObject-activeInHierarchy.md) are `false`.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Calls the function ApplyDamage with a value of 5
        gameObject.SendMessageUpwards("ApplyDamage", 5.0);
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

Additional resources: [MonoBehaviour](MonoBehaviour.md), [GameObject.SendMessage](GameObject.SendMessage.md)
