---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Component.SendMessageUpwards.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Component.SendMessageUpwards.html"
source_sha256: 46d93aefc24e89eaac3652d0983a71b5e26428d3c6247749e1f0d22c951755e4
---

# [Component](Component.md).SendMessageUpwards

## Declaration

```csharp
public void SendMessageUpwards(string methodName,
SendMessageOptions options);
```

## Declaration

```csharp
public void SendMessageUpwards(string methodName,
object value = null,
SendMessageOptions options = SendMessageOptions.RequireReceiver);
```

### Parameters

| Parameter | Description |
| --- | --- |
| methodName | Name of method to call. |
| value | Optional parameter value for the method. |
| options | Should an error be raised if the method does not exist on the target object? |

### Description

Calls the method named `methodName` on every [MonoBehaviour](MonoBehaviour.md) in this game object and on every ancestor of the behaviour.

The receiving method can choose to ignore the argument by having zero arguments.
If the `options` parameter is set to [SendMessageOptions.RequireReceiver](SendMessageOptions.RequireReceiver.md) an error is printed when the message is not picked up by any component.  
  
Note that messages will not be sent to inactive objects (ie, those that have been deactivated in the editor or with the [GameObject.SetActive](GameObject.SetActive.md) function).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        /// Calls the function ApplyDamage with a value of 5
        SendMessageUpwards("ApplyDamage", 5.0);
    }

    // Every script attached to this game object and any ancestor
    // that has a ApplyDamage function will be called.
    void ApplyDamage(float damage)
    {
        print(damage);
    }
}
```
